# KAN-19 – \[TC-004\] Transmission and Reception at 9,600 Baud

- Type: Subtask
- Status: Done
- Priority: High

Parent: [KAN-6](KAN-6.md)

## Description

### Objective

Verify the transmission and reception performance of the VLC system at a transmission distance of 10 cm and a symbol rate of 9,600 baud.

Evaluate signal synchronization, image reconstruction, data integrity, reception time, effective throughput, packet statistics, RLNC recovery, and transmission stability across ten reception trials.


### Preconditions

- The FPGA transmitter and ESP32-S3 receiver are operating normally.
- The transmission distance is set to 10 cm.
- The LED transmitter and photodiode receiver are correctly aligned.
- The Web monitoring interface and TFT display are accessible.
- The FPGA transmission data has been generated using the prepared test image.
- The transmitter and receiver are configured for 9,600 baud.
- The photodiode receiver has been adjusted to a suitable operating condition.
- The reception history and transmission timer are available.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Configured baud rate | 9,600 baud |
| Theoretical symbol period | 104.167 µs |
| Theoretical data rate after 4B5B overhead | 7.68 kbps |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Image resolution | 400 × 284 pixels |
| JPEG quality | 80 |
| Modulation | OOK |
| Line coding | 4B5B + NRZI |
| Payload size | 128 bytes |
| FEC method | RLNC |
| FEC redundancy | 20% |
| Maximum RLNC generation size | 64 packets |
| Generated transmission packets | 390 |
| Required reception packets | 304 |
| Estimated transmission cycle time | Approximately 53.3 s |
| RX signal inversion | Enabled |
| FPGA baud synchronization | Enabled |
| Test repetitions | 10 |
| Reception timeout | 120 s per trial (proposed) |


### Test Checklist


#### Phase 1 – Test Configuration

- [x] Set the transmission distance to 10 cm.
- [x] Configure the transmitter and receiver to 9,600 baud.
- [x] Verify the test image and transmission parameters.
- [x] Verify LED and photodiode alignment.
- [x] Establish and record the photodiode receiver adjustment.
- [x] Verify the selected reception mode.


#### Phase 2 – Signal Synchronization

- [x] Start a new reception session.
- [x] Verify incoming optical signal detection.
- [x] Record the estimated baud rate.
- [x] Record the learned edge delay.
- [x] Record the learned symbol period.
- [x] Record the preamble lock count and dropped edges.
- [x] Evaluate signal synchronization behavior.


#### Phase 3 – Image Reception and Data Integrity

- [x] Monitor the image reception progress.
- [x] Verify successful image reconstruction.
- [x] Verify the received file name and file size.
- [x] Verify CRC32 validation.
- [x] Verify the received image on the Web interface.
- [x] Verify the received image on the TFT display.


#### Phase 4 – Performance and Packet Statistics

- [x] Record the reception start time and completion time.
- [x] Record the final reception time.
- [x] Calculate the effective throughput.
- [x] Record the number of good packets.
- [x] Record the number of error packets.
- [x] Record the number of FEC-recovered packets.
- [x] Record the number of remaining missing packets.
- [x] Verify the reception history record.


#### Phase 5 – Transmission Stability

- [x] Perform ten reception trials under the same test conditions.
- [x] Verify independent packet statistics and timing measurements.
- [x] Record unsuccessful or timed-out reception attempts.
- [x] Calculate the reception success rate.
- [x] Calculate the average, minimum, and maximum reception times.
- [x] Calculate the sample standard deviation of successful reception times.
- [x] Calculate the average effective throughput.
- [x] Evaluate transmission stability across all trials.


### Expected Result

- The receiver successfully detects and synchronizes with the optical signal at 9,600 baud.
- The learned timing parameters are available for monitoring.
- The transmitted image is reconstructed with valid CRC32 verification.
- The received image is displayed correctly on the Web interface and TFT.
- Reception time and packet statistics are recorded independently for each trial.
- RLNC recovery is performed when required.
- Ten reception trials are documented.
- Reception performance and stability are evaluated based on the recorded results.


### Actual Result

The transmission and reception performance of the VLC system was evaluated at a transmission distance of 10 cm and a symbol rate of 9,600 baud.

Existing test evidence and reception records from TC-023, TC-024, TC-025, and TC-026 were reused under the same nominal transmission configuration.

A total of 11 test executions were recorded, consisting of ten normal reception trials and one intentionally induced failure condition to verify the reception timeout handling functionality.


#### 1. Test Configuration


| Parameter | Actual Value |
| --- | --- |
| Transmission distance | 10 cm |
| Transmitter | PYNQ-Z2 FPGA |
| Receiver | ESP32-S3 N16R8 |
| Configured baud rate | 9,600 baud |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Image resolution | 400 × 284 pixels |
| JPEG quality | 80 |
| Modulation | OOK |
| Line coding | 4B5B + NRZI |
| Payload size | 128 bytes |
| FEC method | RLNC |
| FEC redundancy | 20% |
| Maximum RLNC generation size | 64 packets |
| Generated transmission packets | 390 |
| Required reception packets | 304 |
| ROM size | 49,314 bytes |
| Preamble configuration | 4 (×5 pulses) |
| Metadata insertion interval | Every 16 packets |
| Inter-packet delay | 1 ms |
| Inter-cycle delay | 20 ms |
| Estimated transmission cycle time | 53.3 s |
| RX signal inversion | Enabled |
| FPGA baud synchronization | Enabled |
| Reception modes | Manual and automatic repeated reception |
| Normal reception trials | 10 |
| Negative testing trials | 1 |
| Total test executions | 11 |


#### 2. Signal Synchronization Results

The receiver successfully detected the incoming optical signal and learned timing parameters consistent with the configured symbol rate.


| Parameter | Observed Value |
| --- | --- |
| Configured baud rate | 9,600 baud |
| Estimated baud rate | 9,600 baud |
| Theoretical symbol period | 104.167 µs |
| Learned symbol period | 104 µs |
| Learned Edge Delay | 9 µs |
| Apparent symbol period deviation | 0.16% |
| Edge frequency | 5,942 edges/s |
| Preamble lock count | 109 (cumulative) |
| Dropped edges | 0 |
| Synchronization status | Successful |

The learned symbol period was consistent with the theoretical symbol period at 9,600 baud.

The Learned Edge Delay parameter provided timing feedback for evaluating synchronization behavior and supporting photodiode receiver adjustment.

No dropped edges were reported in the monitored edge buffer.

These synchronization values represent a documented observation and were not independently recorded for every reception trial.


#### 3. Image Reception and Data Integrity

The ESP32-S3 receiver successfully reconstructed the transmitted JPEG image through 4B5B/NRZI decoding and RLNC error recovery.

The reconstructed image was displayed correctly on both the Web monitoring interface and the physical TFT display.

A representative successful reception session demonstrated the following results:


| Parameter | Actual Result |
| --- | --- |
| Received file | ute.jpg |
| Received file size | 38,735 bytes |
| Image resolution | 400 × 284 pixels |
| Received packets | 304/304 |
| Remaining missing packets | 0 |
| FEC-recovered packets | 13 |
| Completion rate | 100% |
| CRC32 validation | Valid |
| Web image display | Successful |
| TFT image display | Successful |
| Visible image corruption | None observed |

The received image was reconstructed successfully without visible image corruption and passed CRC32 data integrity verification.


#### 4. Normal Testing – Reception Performance Results

Ten normal reception trials were evaluated using reception records collected during previous functional testing.


| Run | Reception Mode | Session | Good Packets | Error Packets | FEC | Time (s) | Goodput (kbps) | CRC32 | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Manual | #7 | 378 | 0 | 0 | 51.50 | 6.02 | Valid | PASS |
| 2 | Manual | #8 | 377 | 0 | 10 | 51.39 | 6.03 | Valid | PASS |
| 3 | Manual | #9 | 377 | 0 | 13 | 51.39 | 6.03 | Valid | PASS |
| 4 | Manual | #10 | 364 | 0 | 12 | 49.63 | 6.24 | Valid | PASS |
| 5 | Manual | #11 | 377 | 1 | 13 | 51.39 | 6.03 | Valid | PASS |
| 6 | Repeat-mode test | #1 | 377 | 0 | 13 | 51.39 | 6.03 | Valid | PASS |
| 7 | Repeat-mode test | #2 | 377 | 0 | 8 | 51.39 | 6.03 | Valid | PASS |
| 8 | Repeat-mode test | #3 | 368 | 1 | 8 | 50.20 | 6.17 | Valid | PASS |
| 9 | Repeat-mode test | #4 | 378 | 1 | 12 | 51.53 | 6.01 | Valid | PASS |
| 10 | Repeat-mode test | #5 | 378 | 0 | 12 | 51.53 | 6.01 | Valid | PASS |

All ten recorded normal reception trials completed successfully with valid CRC32 verification.

The reception times ranged from 49.63 to 51.53 seconds, demonstrating relatively consistent reception performance under the recorded test conditions.

Session identifiers belong to separate reception history records and may be repeated after receiver initialization.


#### 5. Negative Testing – Reception Timeout Handling

An additional negative test was intentionally performed to verify the timeout handling functionality of the ESP32-S3 receiver during incomplete image reception.

The reception session was deliberately subjected to a failure condition to prevent successful image reconstruction and trigger the timeout mechanism.

During the test, reception progress reached 152 out of 304 required packets, corresponding to 50% completion.

When no further reception progress was detected, the Web monitoring interface displayed a timeout warning and a countdown indicating the remaining time before session termination.

At an elapsed reception time of 55.4 seconds, the remaining timeout countdown was approximately 1.6 seconds.

The incomplete reception session was subsequently terminated and recorded in the transmission history.


| Parameter | Actual Result |
| --- | --- |
| Test type | Negative Testing |
| Failure condition | Intentionally induced |
| Transmission distance | 10 cm |
| Baud rate | 9,600 baud |
| Test image | ute.jpg |
| Reception progress at warning | 50% |
| Available packets at warning | 152/304 |
| Good packets | 198 |
| Error packets | 0 |
| FEC-recovered packets | 0 |
| Elapsed time at warning | 55.4 s |
| Remaining timeout countdown | 1.6 s |
| Reception start | 17/12/2026 00:43:08 |
| Reception end | 17/12/2026 00:44:05 |
| Final session duration | 56.99 s |
| Image reconstruction | Incomplete, as expected |
| CRC32 validation | Not completed |
| Timeout warning | Displayed correctly |
| Timeout countdown | Displayed correctly |
| Automatic session termination | Successful |
| Timeout history recording | Successful |
| Recorded session outcome | Cancelled due to timeout |
| Negative test result | PASS |

The receiver successfully detected stalled reception progress, displayed the timeout warning, terminated the incomplete session, and recorded the timeout event in the transmission history.

Although no error packets were recorded, the available data was insufficient to reconstruct the complete image.

The timeout handling mechanism prevented the receiver from waiting indefinitely for incomplete data.

Since the failure condition was intentionally induced, this session was excluded from the normal reception success rate and successful reception performance statistics.


#### 6. Statistical Summary


##### Normal Reception Performance


| Parameter | Actual Result |
| --- | --- |
| Normal reception trials | 10 |
| Successful reception trials | 10 |
| Failed normal reception trials | 0 |
| Observed reception success rate | 100% |
| Observed reception failure rate | 0% |
| Average reception time | 51.13 s |
| Minimum reception time | 49.63 s |
| Maximum reception time | 51.53 s |
| Sample standard deviation | 0.66 s |
| Reception time range | 1.90 s |
| Average effective throughput | 6.06 kbps |
| Minimum effective throughput | 6.01 kbps |
| Maximum effective throughput | 6.24 kbps |
| Theoretical data rate after 4B5B overhead | 7.68 kbps |
| Effective throughput relative to theoretical data rate | Approximately 78.92% |
| Total good packets | 3,751 |
| Average good packets | 375.1 |
| Total error packets | 3 |
| Average error packets | 0.3 |
| Total FEC-recovered packets | 101 |
| Average FEC-recovered packets | 10.1 |
| Valid CRC32 sessions | 10/10 |

Effective throughput was calculated using the optimized image size and the measured successful reception time.

Reception time and effective throughput statistics were calculated using the ten normal reception trials only.


##### Negative Testing Summary


| Parameter | Actual Result |
| --- | --- |
| Intentional timeout tests | 1 |
| Successful timeout handling tests | 1 |
| Failed timeout handling tests | 0 |
| Negative testing pass rate | 100% |
| Timeout warning | PASS |
| Timeout countdown | PASS |
| Automatic session termination | PASS |
| Timeout history recording | PASS |


##### Overall Test Execution Summary


| Test Category | Executed | Passed | Failed |
| --- | --- | --- | --- |
| Normal reception testing | 10 | 10 | 0 |
| Negative timeout testing | 1 | 1 | 0 |
| Total | 11 | 11 | 0 |

The intentionally timed-out reception session was classified as a passed negative test because the system responded to the induced failure condition as expected.


#### 7. Functional Verification Summary


| Test Item | Actual Result |
| --- | --- |
| Physical transmission distance | Verified |
| Baud rate configuration | PASS |
| Optical signal detection | PASS |
| Signal synchronization | PASS |
| Learned Edge Delay monitoring | PASS |
| Learned symbol period monitoring | PASS |
| Image transmission and reconstruction | PASS |
| CRC32 data integrity validation | PASS |
| Web image display | PASS |
| TFT image display | PASS |
| Reception time measurement | Observed |
| Effective throughput calculation | Completed |
| Packet statistics monitoring | Observed |
| RLNC packet recovery | PASS in observed recovery cases |
| Reception history recording | Observed |
| Sequential reception | Observed |
| Independent session timing | Verified in documented reset test |
| Timeout warning | PASS |
| Timeout countdown | PASS |
| Automatic timeout termination | PASS |
| Timeout history recording | PASS |
| Transmission stability | Evaluated across ten recorded normal trials |
| Per-session synchronization measurements | Representative observation only |


### Test Result

**PASS – Observed normal reception and negative timeout testing.**

- Normal reception testing: 10/10 successful recorded sessions.
- CRC32 data integrity verification: 10/10 valid results.
- Negative timeout testing: 1/1 successful test.
- Image reconstruction and display: Successfully verified.
- Timeout warning and automatic session termination: Successfully verified.

All recorded test executions achieved their respective expected outcomes.

Final performance dataset acceptance is subject to confirmation of the reused reception records and consistency of firmware and measurement conditions.


### Evidence

- TC004\_01\_Transmission\_Distance\_10cm.jpg – Physical measurement of the transmission distance.
- TC004\_02\_Learned\_Edge\_Delay.jpg – Learned edge delay, learned symbol period, and synchronization parameters.
- TC004\_03\_Reception\_Statistics.jpg – Successful image reception, packet statistics, and packet map.
- TC004\_04\_Transmission\_Configuration.jpg – FPGA transmission configuration and optimized image parameters.
- TC004\_05\_Web\_Image\_Display.jpg – Successfully reconstructed image displayed on the Web interface.
- TC004\_06\_TFT\_Image\_Display.jpg – Successfully received image displayed on the physical TFT screen.
- TC004\_07\_Manual\_Reception\_History.jpg – Reception history of five manual reception sessions.
- TC004\_08\_Receiver\_Configuration.jpg – ESP32-S3 receiver configuration.
- TC004\_09\_Automatic\_Reception\_History.jpg – Reception history from repeated reception testing.
- TC004\_10\_Reception\_Timeout\_History.jpg – Intentionally induced timeout session recorded in the reception history.
- TC004\_11\_Reception\_Timeout\_Warning.jpg – Timeout warning and countdown during incomplete reception.

Existing evidence from TC-023, TC-024, TC-025, and TC-026 was reused to support the verification of transmission configuration, synchronization, image reception, session management, and display functionalities.


### Conclusion

The VLC system demonstrated successful image transmission and reception at a transmission distance of 10 cm and a symbol rate of 9,600 baud.

The receiver achieved a learned symbol period of 104 µs, corresponding closely to the theoretical symbol period of 104.167 µs. A Learned Edge Delay of 9 µs was observed, and no dropped edges were reported in the documented synchronization observation.

All ten recorded normal reception trials completed successfully with valid CRC32 verification, achieving an observed reception success rate of 100%.

The average reception time was 51.13 seconds, with a sample standard deviation of approximately 0.66 seconds. The average effective throughput was approximately 6.06 kbps.

A total of 101 packets were reported as recovered using RLNC across the ten normal reception trials, demonstrating the contribution of the error recovery mechanism to successful image reconstruction.

The transmitted image was successfully reconstructed and displayed on both the Web monitoring interface and the physical TFT display.

The additional negative test confirmed that the receiver could detect stalled reception progress, display a timeout warning and countdown, automatically terminate an incomplete reception session, and record the timeout event in the transmission history.

The intentionally induced timeout was evaluated separately and was not included in the normal reception failure rate or successful reception performance statistics.

Overall, the observed results demonstrate the feasibility of image transmission, signal synchronization, data integrity verification, RLNC recovery, session management, and timeout handling at 9,600 baud.

The recorded results provide a preliminary performance baseline for subsequent testing at 19,200, 38,400, 57,600, and 115,200 baud under the same transmission distance.

## Reviewed comments

## Reviewed attachments

- [TC004\_01\_Transmission\_Distance\_10cm.jpg](../evidence/KAN-19/10073_TC004_01_Transmission_Distance_10cm.jpg)
  ![Evidence](../evidence/KAN-19/10073_TC004_01_Transmission_Distance_10cm.jpg)
- [TC004\_02\_Learned\_Edge\_Delay.jpg](../evidence/KAN-19/10068_TC004_02_Learned_Edge_Delay.jpg)
  ![Evidence](../evidence/KAN-19/10068_TC004_02_Learned_Edge_Delay.jpg)
- [TC004\_03\_Reception\_Statistics.jpg](../evidence/KAN-19/10071_TC004_03_Reception_Statistics.jpg)
  ![Evidence](../evidence/KAN-19/10071_TC004_03_Reception_Statistics.jpg)
- [TC004\_04\_Transmission\_Configuration.jpg](../evidence/KAN-19/10072_TC004_04_Transmission_Configuration.jpg)
  ![Evidence](../evidence/KAN-19/10072_TC004_04_Transmission_Configuration.jpg)
- [TC004\_05\_Web\_Image\_Display.jpg](../evidence/KAN-19/10074_TC004_05_Web_Image_Display.jpg)
  ![Evidence](../evidence/KAN-19/10074_TC004_05_Web_Image_Display.jpg)
- [TC004\_06\_TFT\_Image\_Display.jpg](../evidence/KAN-19/10070_TC004_06_TFT_Image_Display.jpg)
  ![Evidence](../evidence/KAN-19/10070_TC004_06_TFT_Image_Display.jpg)
- [TC004\_07\_Manual\_Reception\_History.jpg](../evidence/KAN-19/10065_TC004_07_Manual_Reception_History.jpg)
  ![Evidence](../evidence/KAN-19/10065_TC004_07_Manual_Reception_History.jpg)
- [TC004\_08\_Receiver\_Configuration.jpg](../evidence/KAN-19/10067_TC004_08_Receiver_Configuration.jpg)
  ![Evidence](../evidence/KAN-19/10067_TC004_08_Receiver_Configuration.jpg)
- [TC004\_09\_Automatic\_Reception\_History.jpg](../evidence/KAN-19/10069_TC004_09_Automatic_Reception_History.jpg)
  ![Evidence](../evidence/KAN-19/10069_TC004_09_Automatic_Reception_History.jpg)
- [TC004\_10\_Reception\_Timeout\_History.jpg](../evidence/KAN-19/10066_TC004_10_Reception_Timeout_History.jpg)
  ![Evidence](../evidence/KAN-19/10066_TC004_10_Reception_Timeout_History.jpg)
- [TC004\_11\_Reception\_Timeout\_Warning.jpg](../evidence/KAN-19/10064_TC004_11_Reception_Timeout_Warning.jpg)
  ![Evidence](../evidence/KAN-19/10064_TC004_11_Reception_Timeout_Warning.jpg)

