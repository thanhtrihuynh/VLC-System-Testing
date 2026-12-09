"""Export reviewed Jira KAN-4 work items to Markdown; no Jira writes."""
import base64
import json
import os
import re
import shutil
import tempfile
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError

ROOT = 'KAN-4'
OUTPUT = Path('jira-portfolio')
SITE = 'https://thanhtrihuynh3705.atlassian.net'
FIELDS = ['summary', 'description', 'status', 'priority', 'issuetype', 'parent', 'labels', 'attachment']
PUBLIC = 'portfolio-public'

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def api(path, params=None, data=None, binary=False):
    base = os.environ.get('JIRA_API_BASE', '').strip().rstrip('/') or SITE
    if base != SITE and not re.fullmatch(r'https://api\.atlassian\.com/ex/jira/[A-Za-z0-9-]+', base):
        raise ValueError('Invalid JIRA_API_BASE')
    auth = base64.b64encode((os.environ['JIRA_EMAIL'] + ':' + os.environ['JIRA_API_TOKEN']).encode()).decode()
    url = base + '/rest/api/3/' + path
    if params:
        url += '?' + urlencode(params)
    headers = {'Authorization': 'Basic ' + auth, 'Accept': '*/*' if binary else 'application/json'}
    if data is not None:
        headers['Content-Type'] = 'application/json'
    req = Request(url, data=json.dumps(data).encode() if data is not None else None, headers=headers)
    try:
        # Do not forward credentials to another host on redirects.
        with build_opener(NoRedirect()).open(req, timeout=90) as response:
            raw = response.read(25 * 1024 * 1024 + 1)
    except HTTPError as exc:
        raise RuntimeError(f'Jira API request failed: HTTP {exc.code} ({path.split("/")[0]})') from None
    if len(raw) > 25 * 1024 * 1024:
        raise RuntimeError('API response exceeds 25 MiB limit')
    return raw if binary else json.loads(raw)


def children(key):
    token = None
    while True:
        body = {'jql': f'parent = "{key}" ORDER BY key ASC', 'fields': FIELDS, 'maxResults': 100}
        if token:
            body['nextPageToken'] = token
        page = api('search/jql', data=body)
        yield from page.get('issues', [])
        nxt = page.get('nextPageToken')
        if not nxt:
            if page.get('isLast') is False:
                raise RuntimeError('Jira pagination incomplete')
            break
        if nxt == token:
            raise RuntimeError('Repeated Jira pagination token')
        token = nxt


def tree():
    root = api('issue/' + ROOT, {'fields': ','.join(FIELDS)})
    pending = [root]
    seen = {}
    while pending:
        issue = pending.pop(0)
        key = issue['key']
        if not re.fullmatch(r'[A-Z][A-Z0-9_]*-\d+', key):
            raise ValueError('Unexpected Jira work item key')
        if key in seen:
            continue
        seen[key] = issue
        pending.extend(children(key))
    return seen


def esc(text):
    # Treat Jira text as text rather than raw GitHub HTML or Markdown links.
    text = str(text or '').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return re.sub(r'([\\`*_\[\]~|!])', r'\\\1', text)


def adf(n):
    if not n:
        return ''
    if isinstance(n, str):
        return esc(n)
    kind = n.get('type', '')
    attrs = n.get('attrs', {})
    nodes = n.get('content', [])
    text = ''.join(adf(c) for c in nodes)
    if kind == 'text':
        t = esc(n.get('text', ''))
        for m in n.get('marks', []):
            if m.get('type') == 'strong': t = '**' + t + '**'
            elif m.get('type') == 'em': t = '*' + t + '*'
            elif m.get('type') == 'strike': t = '~~' + t + '~~'
        return t
    if kind == 'hardBreak': return '\n'
    if kind == 'heading': return '\n' + '#' * min(6, max(2, int(attrs.get('level', 2)) + 1)) + ' ' + text.strip() + '\n\n'
    if kind == 'paragraph': return text + '\n\n'
    if kind == 'taskItem': return ('- [x] ' if attrs.get('state') == 'DONE' else '- [ ] ') + text.strip().replace('\n', ' ') + '\n'
    if kind == 'taskList': return text + '\n'
    if kind == 'listItem': return text.strip()
    if kind in ('bulletList', 'orderedList'):
        return '\n'.join(('- ' if kind == 'bulletList' else '1. ') + adf(c).strip().replace('\n', '\n  ') for c in nodes) + '\n\n'
    if kind == 'table':
        rows = [[adf(c).strip().replace('\n', ' ') for c in r.get('content', [])] for r in nodes]
        if not rows or not rows[0]: return ''
        width = max(map(len, rows))
        rows = [r + [''] * (width - len(r)) for r in rows]
        return '\n' + '\n'.join(['| ' + ' | '.join(rows[0]) + ' |', '| ' + ' | '.join(['---'] * width) + ' |'] + ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]) + '\n\n'
    if kind == 'rule': return '\n---\n\n'
    if kind == 'mention': return '[mention omitted]'
    if kind in ('media', 'mediaInline', 'mediaSingle', 'mediaGroup'): return '[embedded media; see approved attachments]\n'
    if kind in ('inlineCard', 'blockCard', 'embedCard'): return '[linked content omitted]'
    if kind == 'codeBlock': return '\n' + '\n'.join('    ' + line for line in text.splitlines()) + '\n\n'
    return text


def name(fields, key):
    return (fields.get(key) or {}).get('name', '')


def comments(key):
    start = 0
    while True:
        page = api('issue/' + key + '/comment', {'startAt': start, 'maxResults': 100})
        entries = page.get('comments', [])
        for c in entries:
            if not c.get('visibility') and not c.get('jsdPublic') is False:
                yield c
        start += len(entries)
        if start >= page.get('total', 0): break
        if not entries: raise RuntimeError('Incomplete comment pagination')


def attachments(fields, key, dest):
    links = []
    for a in fields.get('attachment') or []:
        aid = str(a['id'])
        if not aid.isdigit(): raise ValueError('Invalid attachment ID')
        filename = re.sub(r'[^A-Za-z0-9._-]', '_', a['filename'])[:120]
        if not filename or filename in ('.', '..'): filename = 'attachment'
        ext = Path(filename).suffix.lower()
        if ext not in {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.pdf', '.xlsx', '.csv', '.txt', '.mp4'}:
            continue
        if a.get('size', 0) > 20 * 1024 * 1024: continue
        rel = Path('evidence') / key / (aid + '_' + filename)
        path = dest / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = api('attachment/content/' + aid, {'redirect': 'false'}, binary=True)
        if a.get('size') is not None and len(raw) != a['size']:
            raise RuntimeError('Attachment size mismatch')
        path.write_bytes(raw)
        link = '../' + rel.as_posix()
        links.append(f'- [{esc(filename)}]({link})')
        if ext in {'.png', '.jpg', '.jpeg', '.webp', '.gif'}:
            links.append(f'  ![Evidence]({link})')
    return links


def generate(issues, dest):
    (dest / 'issues').mkdir(parents=True)
    published = {k: i for k, i in issues.items() if PUBLIC in (i['fields'].get('labels') or [])}
    lines = ['# VLC QA Testing Portfolio', '', 'Automatically exported from Jira. Only explicitly approved work items are listed.', '', '| Key | Work item | Type | Status | Parent |', '|---|---|---|---|---|']
    for k, issue in published.items():
        f = issue['fields']
        parent = (f.get('parent') or {}).get('key', '')
        parent_link = f'[{parent}](issues/{parent}.md)' if parent in published else '—'
        lines.append(f'| [{k}](issues/{k}.md) | {esc(f.get("summary"))} | {esc(name(f,"issuetype"))} | {esc(name(f,"status"))} | {parent_link} |')
        doc = [f'# {k} – {esc(f.get("summary"))}', '', f'- Type: {esc(name(f,"issuetype"))}', f'- Status: {esc(name(f,"status"))}', f'- Priority: {esc(name(f,"priority"))}', '']
        if parent in published: doc += [f'Parent: [{parent}]({parent}.md)', '']
        doc += ['## Description', '', adf(f.get('description')).strip() or 'No description.', '']
        labels = f.get('labels') or []
        if 'portfolio-comments' in labels:
            doc += ['## Reviewed comments', '']
            for c in comments(k): doc += [adf(c.get('body')).strip(), '', '---', '']
        if 'portfolio-evidence' in labels:
            doc += ['## Reviewed attachments', ''] + attachments(f, k, dest) + ['']
        (dest / 'issues' / (k + '.md')).write_text('\n'.join(doc) + '\n', encoding='utf-8')
    if not published: lines += ['', 'No work items currently approved for publication.']
    lines += ['', 'Status reflects Jira workflow, not necessarily PASS/FAIL. See the work item description for recorded test results.', '']
    (dest / 'README.md').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Exported {len(published)} approved work items.')


def main():
    issues = tree()
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        staged = Path(tmp) / 'export'
        generate(issues, staged)
        # Replace only generated folder after successful full export.
        if OUTPUT.exists(): shutil.rmtree(OUTPUT)
        shutil.move(str(staged), str(OUTPUT))

if __name__ == '__main__':
    main()
