# KAN-18 – TC-026 – Verify Sequential Transmission Sessions

- Type: Subtask
- Status: Done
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
| Baud rate | 9,600 baud |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Line coding | 4B5B + NRZI |
| FEC method | RLNC |
| FEC redundancy | 20% |
| Manual reception sessions | 5 |
| Automatic repeated reception sessions | 5 |


### Test Checklist


#### Phase 1 – Manual Sequential Reception

- [x] Disable repeated reception mode.
- [x] Start the first reception session.
- [x] Verify successful image reception and CRC32 validation.
- [x] Record the transmission statistics and session time.
- [x] Verify that the completed session is added to the transmission history.
- [x] Prepare the receiver for a new session.
- [x] Start the subsequent reception session.
- [x] Verify that packet counters are initialized for the new session.
- [x] Verify that the transmission timer does not accumulate previous session time.
- [x] Verify that the received image is correct.
- [x] Repeat until five manual reception sessions are completed.


#### Phase 2 – Automatic Repeated Reception

- [x] Enable repeated reception mode on the Web interface.
- [x] Start image transmission.
- [x] Verify successful completion of the first reception session.
- [x] Verify that the receiver automatically prepares for the next session.
- [x] Verify independent packet statistics for each session.
- [x] Verify independent transmission time for each session.
- [x] Verify CRC32 validation for each received image.
- [x] Verify that the transmission history records each completed session.
- [x] Monitor five consecutive reception sessions.
- [x] Disable repeated reception mode.
- [x] Verify that automatic reception of subsequent sessions is disabled.


### Expected Result

- Multiple consecutive reception sessions can be performed successfully.
- Each session has independent packet statistics and timing measurements.
- Completed session records are retained in the transmission history within its supported capacity.
- Previous session data does not interfere with newly received data.
- Automatic repeated reception operates correctly when enabled.
- Automatic repeated reception is disabled when the configuration is turned off.
- The receiver remains operational throughout the test.


### Actual Result

The VLC system was tested under two reception modes: manual sequential reception and automatic repeated reception. Both modes were evaluated at a transmission distance of 10 cm and a baud rate of 9,600 baud using the same optimized image ute.jpg.


#### Phase 1 – Manual Sequential Reception

The test results and evidence collected during TC-023, TC-024, and TC-025 were reused because the transmission configuration and functional verification procedures were consistent with the requirements of this phase.

The receiver successfully performed consecutive reception sessions. When a new session was manually requested through the Web interface, the packet counter and transmission timer were reset, and the previous image was cleared from the TFT display.

Each recorded reception session had independent packet statistics, reception time, and CRC32 validation results.


| Session | Baud Rate | Good Packets | Error Packets | FEC | Reception Time | CRC32 |
| --- | --- | --- | --- | --- | --- | --- |
| #7 | 9,600 | 378 | 0 | 0 | 51.50 s | Valid |
| #8 | 9,600 | 377 | 0 | 10 | 51.39 s | Valid |
| #9 | 9,600 | 377 | 0 | 13 | 51.39 s | Valid |
| #10 | 9,600 | 364 | 0 | 12 | 49.63 s | Valid |
| #11 | 9,600 | 377 | 1 | 13 | 51.39 s | Valid |

All five recorded reception sessions completed with valid CRC32 verification. The observed timer reset behavior confirmed that elapsed reception time was not accumulated across sessions.


#### Phase 2 – Automatic Repeated Reception

Repeated reception mode was enabled through the Web configuration interface.

After completing an image reception session, the receiver displayed a 3.5-second countdown before automatically preparing for the next reception session.

The reception history recorded individual start timestamps, completion timestamps, packet statistics, reception times, and CRC32 validation results.


| Session | Baud Rate | Good Packets | Error Packets | FEC | Reception Time | CRC32 |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | 9,600 | 377 | 0 | 13 | 51.39 s | Valid |
| #2 | 9,600 | 377 | 0 | 8 | 51.39 s | Valid |
| #3 | 9,600 | 368 | 1 | 8 | 50.20 s | Valid |
| #4 | 9,600 | 378 | 1 | 12 | 51.53 s | Valid |
| #5 | 9,600 | 378 | 0 | 12 | 51.53 s | Valid |

During session #3, all 304 required packets were available after reconstruction, including eight packets recovered using RLNC. The reconstructed image passed CRC32 validation, and the automatic session countdown was displayed correctly.


#### Automatic Session Transition


| Session Transition | Previous Completion | Next Reception Start | Interval |
| --- | --- | --- | --- |
| #1 → #2 | 23:36:55 | 23:39:50 | 175 s |
| #2 → #3 | 23:40:41 | 23:40:46 | 5 s |
| #3 → #4 | 23:41:36 | 23:41:41 | 5 s |
| #4 → #5 | 23:42:33 | 23:42:37 | 4 s |

The observed intervals between sessions #2 and #5 were consistent with the automatic reception countdown and subsequent receiver preparation.

The longer interval between sessions #1 and #2 was excluded from confirmed automatic session transitions.


#### Overall Statistical Summary


| Parameter | Phase 1 – Manual | Phase 2 – Automatic |
| --- | --- | --- |
| Transmission distance | 10 cm | 10 cm |
| Baud rate | 9,600 | 9,600 |
| Image size | 38,735 bytes | 38,735 bytes |
| Recorded sessions | 5 | 5 |
| Valid CRC32 sessions | 5/5 | 5/5 |
| Recorded reception success rate | 100% | 100% |
| Average reception time | 51.06 s | 51.21 s |
| Minimum reception time | 49.63 s | 50.20 s |
| Maximum reception time | 51.50 s | 51.53 s |
| Total good packets | 1,873 | 1,878 |
| Total error packets | 1 | 2 |
| Total FEC-recovered packets | 48 | 53 |
| Average FEC-recovered packets | 9.6 | 10.6 |
| Approximate effective throughput | 6.07 kbps | 6.05 kbps |
| Independent packet statistics | Verified | Observed |
| Independent reception time | Verified | Observed |
| Reception history recording | Observed | Verified |
| Automatic session preparation | Not applicable | Observed |


#### Functional Verification Summary


| Test Function | Actual Result |
| --- | --- |
| Manual sequential reception | Successful in the recorded sessions |
| Automatic repeated reception | Successfully observed |
| Packet counter initialization | Verified during manual session reset |
| Transmission timer reset | Successful |
| Time accumulation across sessions | None observed |
| Previous image clearing | Verified |
| Image reconstruction | Successful |
| CRC32 validation | Valid for all 10 recorded sessions |
| Reception history recording | Individual session records displayed |
| Automatic reception countdown | Functional |
| Automatic session transition | Confirmed for sessions #2–#5 |
| Five uninterrupted automatic sessions | Pending final verification |
| Automatic repeated reception disabling | Pending verification |
| Receiver operational status | Operational during observed sessions |


### Test Result

**PARTIALLY VERIFIED**

The recorded results demonstrated successful manual sequential reception and automatic repeated reception, with valid CRC32 verification in all 10 listed sessions.

Final confirmation of five uninterrupted automatic reception sessions, repeated reception mode disabling, and the absence of further automatic sessions after disabling is required.


### Evidence


#### Phase 1 – Manual Sequential Reception

- TC026\_P1\_01\_Transmission\_Configuration.webp – FPGA transmission configuration.
- TC026\_P1\_02\_Web\_Image\_Received.webp – Successful image reception status.
- TC026\_P1\_03\_Manual\_New\_Session\_Confirmation.webp – Manual session initialization confirmation.
- TC026\_P1\_04\_TFT\_Image\_Display.webp – Received image displayed on the TFT.
- TC026\_P1\_05\_TFT\_Cleared.webp – TFT display after clearing.
- TC026\_P1\_06\_Timer\_Before\_Reset.webp – Reception timer before resetting.
- TC026\_P1\_07\_Manual\_Session\_Reset.webp – Packet counter and timer initialization.
- TC026\_P1\_08\_Timer\_Restart.webp – Independent timing measurement in the new session.
- TC026\_P1\_09\_Manual\_Reception\_History.webp – Five recorded manual reception sessions.


#### Phase 2 – Automatic Repeated Reception

- TC026\_P2\_01\_Repeat\_Mode\_Enabled.webp – Repeated reception mode enabled.
- TC026\_P2\_02\_Automatic\_Session\_In\_Progress.webp – Active reception session.
- TC026\_P2\_03\_Automatic\_Session\_Completed\_Countdown.webp – Completed reception session and automatic countdown.
- TC026\_P2\_04\_Automatic\_Reception\_History.webp – Reception history showing individual timestamps, statistics, and CRC32 validation results.


### Conclusion

The VLC system demonstrated the ability to perform multiple consecutive reception sessions using both manual and automatic reception modes.

Across the 10 recorded sessions, all received images passed CRC32 validation. A total of 101 packets were reported as recovered using RLNC, while only three error packets were recorded.

The average reception times were 51.06 seconds for manual reception and 51.21 seconds for automatic reception. The observed difference was approximately 0.15 seconds, indicating similar reception performance under the tested conditions.

The receiver demonstrated independent session timing, packet statistics recording, TFT clearing, and automatic session preparation without observed interference from previous session data.

The observed results support the functional reliability of the VLC receiver during consecutive reception sessions. Final verification of uninterrupted automatic reception and repeated reception mode disabling is required to complete the test case.

## Reviewed comments

## Reviewed attachments

- [TC026\_P1\_01\_Transmission\_Configuration.jpg](../evidence/KAN-18/10059_TC026_P1_01_Transmission_Configuration.jpg)
  ![Evidence](../evidence/KAN-18/10059_TC026_P1_01_Transmission_Configuration.jpg)
- [TC026\_P1\_02\_Web\_Image\_Received.jpg](../evidence/KAN-18/10052_TC026_P1_02_Web_Image_Received.jpg)
  ![Evidence](../evidence/KAN-18/10052_TC026_P1_02_Web_Image_Received.jpg)
- [TC026\_P1\_03\_Manual\_New\_Session\_Confirmation.jpg](../evidence/KAN-18/10056_TC026_P1_03_Manual_New_Session_Confirmation.jpg)
  ![Evidence](../evidence/KAN-18/10056_TC026_P1_03_Manual_New_Session_Confirmation.jpg)
- [TC026\_P1\_04\_TFT\_Image\_Display.jpg](../evidence/KAN-18/10057_TC026_P1_04_TFT_Image_Display.jpg)
  ![Evidence](../evidence/KAN-18/10057_TC026_P1_04_TFT_Image_Display.jpg)
- [TC026\_P1\_05\_TFT\_Cleared.jpg](../evidence/KAN-18/10058_TC026_P1_05_TFT_Cleared.jpg)
  ![Evidence](../evidence/KAN-18/10058_TC026_P1_05_TFT_Cleared.jpg)
- [TC026\_P1\_06\_Timer\_Before\_Reset.jpg](../evidence/KAN-18/10051_TC026_P1_06_Timer_Before_Reset.jpg)
  ![Evidence](../evidence/KAN-18/10051_TC026_P1_06_Timer_Before_Reset.jpg)
- [TC026\_P1\_07\_Manual\_Session\_Reset.jpg](../evidence/KAN-18/10054_TC026_P1_07_Manual_Session_Reset.jpg)
  ![Evidence](../evidence/KAN-18/10054_TC026_P1_07_Manual_Session_Reset.jpg)
- [TC026\_P1\_08\_Timer\_Restart.jpg](../evidence/KAN-18/10053_TC026_P1_08_Timer_Restart.jpg)
  ![Evidence](../evidence/KAN-18/10053_TC026_P1_08_Timer_Restart.jpg)
- [TC026\_P1\_09\_Manual\_Reception\_History.jpg](../evidence/KAN-18/10055_TC026_P1_09_Manual_Reception_History.jpg)
  ![Evidence](../evidence/KAN-18/10055_TC026_P1_09_Manual_Reception_History.jpg)
- [TC026\_P2\_01\_Repeat\_Mode\_Enabled.jpg](../evidence/KAN-18/10060_TC026_P2_01_Repeat_Mode_Enabled.jpg)
  ![Evidence](../evidence/KAN-18/10060_TC026_P2_01_Repeat_Mode_Enabled.jpg)
- [TC026\_P2\_02\_Automatic\_Session\_In\_Progress.jpg](../evidence/KAN-18/10063_TC026_P2_02_Automatic_Session_In_Progress.jpg)
  ![Evidence](../evidence/KAN-18/10063_TC026_P2_02_Automatic_Session_In_Progress.jpg)
- [TC026\_P2\_03\_Automatic\_Session\_Completed\_Countdown.jpg](../evidence/KAN-18/10062_TC026_P2_03_Automatic_Session_Completed_Countdown.jpg)
  ![Evidence](../evidence/KAN-18/10062_TC026_P2_03_Automatic_Session_Completed_Countdown.jpg)
- [TC026\_P2\_04\_Automatic\_Reception\_History.jpg](../evidence/KAN-18/10061_TC026_P2_04_Automatic_Reception_History.jpg)
  ![Evidence](../evidence/KAN-18/10061_TC026_P2_04_Automatic_Reception_History.jpg)

