# KAN-18 – TC-026 – Verify Sequential Transmission Sessions

- Type: Subtask
- Status: To Do
- Priority: High

Parent: [KAN-9](KAN-9.md)

## Description

### Objective

Verify the ability of the VLC system to perform multiple consecutive transmission and reception sessions without retaining invalid data, timing values, or packet statistics from previous sessions.


### Preconditions

- FPGA and ESP32-S3 are operating normally.
- The transmission distance is set to 10 cm.
- Baud rate configuration has been verified.
- TFT clearing functionality has been verified.
- Transmission timer functionality has been verified.
- The transmission history interface is accessible.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Baud rate | 57,600 baud |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Line coding | 4B5B + NRZI |
| FEC method | RLNC |
| FEC redundancy | 20% |
| Manual reception sessions | 5 |
| Automatic repeated reception sessions | 5 |


### Test Checklist


#### Phase 1 – Manual Sequential Reception

- [ ] Disable repeated reception mode.
- [ ] Start the first reception session.
- [ ] Verify successful image reception and CRC32 validation.
- [ ] Record the transmission statistics and session time.
- [ ] Verify that the completed session is added to the transmission history.
- [ ] Prepare the receiver for a new session.
- [ ] Start the subsequent reception session.
- [ ] Verify that packet counters are initialized for the new session.
- [ ] Verify that the transmission timer does not accumulate previous session time.
- [ ] Verify that the received image is correct.
- [ ] Repeat until five manual reception sessions are completed.


#### Phase 2 – Automatic Repeated Reception

- [ ] Enable repeated reception mode on the Web interface.
- [ ] Start image transmission.
- [ ] Verify successful completion of the first reception session.
- [ ] Verify that the receiver automatically prepares for the next session.
- [ ] Verify independent packet statistics for each session.
- [ ] Verify independent transmission time for each session.
- [ ] Verify CRC32 validation for each received image.
- [ ] Verify that the transmission history records each completed session.
- [ ] Monitor five consecutive reception sessions.
- [ ] Disable repeated reception mode.
- [ ] Verify that automatic reception of subsequent sessions is disabled.


### Expected Result

- Multiple consecutive reception sessions can be performed successfully.
- Each session has independent packet statistics and timing measurements.
- Completed session records are retained in the transmission history within its supported capacity.
- Previous session data does not interfere with newly received data.
- Automatic repeated reception operates correctly when enabled.
- Automatic repeated reception is disabled when the configuration is turned off.
- The receiver remains operational throughout the test.


### Actual Result

Pending execution.


| Mode | Planned Sessions | Successful Sessions | Failed Sessions | Result |
| --- | --- | --- | --- | --- |
| Manual reception | 5 | TBD | TBD | NOT RUN |
| Automatic reception | 5 | TBD | TBD | NOT RUN |
| Total | 10 | TBD | TBD | NOT RUN |


### Test Result

NOT RUN


### Evidence

- Web interface with repeated reception mode disabled.
- Web interface with repeated reception mode enabled.
- Manual reception session history.
- Automatic reception session history.
- Received images displayed on the TFT.
- Video recording of consecutive reception sessions.


### Conclusion

Pending test execution.

## Reviewed comments

## Reviewed attachments


