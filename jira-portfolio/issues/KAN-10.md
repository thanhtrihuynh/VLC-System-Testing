# KAN-10 – \[REPORT\] Results Analysis and Evaluation

- Type: Task
- Status: Done
- Priority: Medium

Parent: [KAN-4](KAN-4.md)

## Description

### Objective

Consolidate and evaluate the experimental results of the FPGA-based Visible Light Communication (VLC) system across different transmission distances and symbol rates.

Assess overall transmission performance, data integrity, RLNC recovery effectiveness, system reliability, and practical operating limitations. Identify suitable operating configurations and provide recommendations for future system improvements.


### Analysis Scope


| Parameter | Value |
| --- | --- |
| Transmission distances | 10 cm, 20 cm, 40 cm |
| Evaluated symbol rates | 9,600; 19,200; 38,400; 57,600 baud |
| Test configurations | 12 |
| Planned trials per configuration | 10 |
| Total planned reception trials | 120 |
| Test image | ute.jpg |
| Image size | 38,735 bytes |
| Image resolution | 400 × 284 pixels |
| Modulation | OOK |
| Line coding | 4B5B + NRZI |
| Error recovery | GF(256)-based RLNC |
| FEC redundancy | 20% |
| Data integrity verification | CRC16 and CRC32 |
| Analysis method | Comparative and descriptive statistical analysis |
| Reference test cases | TC-008, TC-013, TC-018 |


### Expected Result

- Experimental results from all transmission configurations are consolidated.
- Reception time and effective throughput are compared.
- Packet errors and RLNC recovery requirements are evaluated.
- Data integrity and transmission stability are assessed.
- The highest successfully tested symbol rate is identified.
- Suitable operating configurations are recommended for each transmission distance.
- System limitations and improvement opportunities are documented.


### Actual Result

The VLC system demonstrated successful image transmission using a PYNQ-Z2 FPGA transmitter and an ESP32-S3 receiver at transmission distances of up to 40 cm and symbol rates of up to 57,600 baud.


#### 1. Reception Time Comparison


| Baud rate | 10 cm (s) | 20 cm (s) | 40 cm (s) |
| --- | --- | --- | --- |
| 9,600 | — | 49.995 | 50.771 |
| 19,200 | 25.946 | 25.877 | 25.852 |
| 38,400 | 13.300 | 13.273 | 13.192 |
| 57,600 | 19.414 | 8.977 | 25.778 |

At 9,600 and 19,200 baud, the system demonstrated relatively consistent reception performance under the evaluated conditions.

At 38,400 baud, the average reception time remained approximately 13.2–13.3 seconds across all three transmission distances.

At 57,600 baud, reception time varied significantly. The shortest average reception time was achieved at 20 cm, while longer reception durations were observed at 10 cm and 40 cm.


#### 2. Effective Throughput Comparison


| Baud rate | 10 cm (kbps) | 20 cm (kbps) | 40 cm (kbps) |
| --- | --- | --- | --- |
| 9,600 | — | 6.200 | 6.105 |
| 19,200 | 11.943 | 11.977 | 11.988 |
| 38,400 | 23.300 | 23.348 | 23.492 |
| 57,600 | 16.392 | 34.520 | 12.064 |

Effective throughput was calculated using the original transmitted image payload size and the measured reception duration.

The highest average effective throughput was 34.520 kbps, achieved at 20 cm and 57,600 baud.

The results demonstrate that increasing the configured symbol rate does not necessarily increase effective throughput, particularly when additional transmission cycles are required to recover missing data.


#### 3. Transmission Stability

The 38,400 baud configuration demonstrated consistent reception performance across all evaluated distances.

The 57,600 baud configuration exhibited greater sensitivity to experimental conditions, resulting in increased reception time variation at 10 cm and 40 cm.

Successful reception at higher symbol rates depended on optical alignment, receiver adjustment, signal quality, and the availability of sufficient packets for RLNC decoding.


#### 4. Packet Recovery and Data Integrity

The RLNC mechanism successfully supported image reconstruction despite packet errors and missing packets.

At 40 cm, the average number of FEC-recovered packets increased from 14.9 packets at 38,400 baud to 48.9 packets at 57,600 baud.

Successful reception sessions were recorded with valid CRC32 verification, demonstrating that the reconstructed image data satisfied the implemented integrity checks.

CRC16 verification supported packet-level error detection, while CRC32 verification was used to validate the reconstructed file.

The received image was successfully displayed through the Web monitoring interface and TFT display in documented functional tests.


#### 5. Recommended Operating Configurations


| Distance | Highest successfully tested baud rate | Recommended baud rate |
| --- | --- | --- |
| 10 cm | 57,600 | 38,400 |
| 20 cm | 57,600 | 57,600 |
| 40 cm | 57,600 | 38,400 |
| General operation | 57,600 | 38,400 |

The 38,400 baud configuration is recommended for general operation because it provides consistent effective throughput, relatively short reception times, and stable performance across all three transmission distances.

The 57,600 baud configuration is recommended when suitable optical and receiver conditions can be maintained, particularly under the evaluated 20 cm configuration.


#### 6. Overall System Achievements


| Evaluation item | Result |
| --- | --- |
| Maximum successfully tested distance | 40 cm |
| Maximum successfully tested symbol rate | 57,600 baud |
| Maximum observed average effective throughput | 34.520 kbps |
| Minimum observed average reception time | 8.977 s |
| Recommended general operating baud rate | 38,400 baud |
| Image transmission and reconstruction | Verified |
| RLNC-based packet recovery | Verified |
| CRC32 file integrity verification | Verified |
| Web-based image display | Verified |
| TFT image display | Verified |
| Reception history and timing | Verified |
| Timeout handling | Verified through a dedicated negative test |


#### 7. Observed System Limitations

- Reliable transmission above 57,600 baud was not established.
- High-speed transmission performance was sensitive to optical alignment and receiver adjustment.
- Increased packet loss and recovery requirements could result in multi-cycle reception.
- Higher configured symbol rates did not always provide higher effective throughput.
- Transmission distance alone could not explain all observed performance differences.
- Detailed synchronization parameters were not consistently recorded across all trials.
- The evaluated image size, transmission distances, and experimental conditions were limited.
- The observed success rates represent the recorded test datasets rather than the absolute reliability of the system.


#### 8. Improvement Recommendations

- Improve the optical receiver circuit and signal conditioning.
- Optimize LED driving and photodiode receiver adjustment.
- Improve adaptive timing recovery and signal synchronization.
- Optimize RLNC redundancy according to channel conditions.
- Implement adaptive baud rate selection based on reception quality.
- Reduce repeated packet transmission and multi-cycle reception latency.
- Extend testing to longer transmission distances and different ambient lighting conditions.
- Evaluate additional image sizes and file types.
- Improve automated collection of synchronization and performance statistics.


### Test Result

**PASS – Results Analysis and Evaluation Completed**

The experimental results demonstrate the feasibility of image transmission using the implemented VLC architecture.

The system successfully supported image reconstruction, packet recovery, data integrity verification, Web monitoring, and TFT image display within the evaluated operating conditions.

Performance limitations at higher symbol rates were identified and documented.


### Evidence

- TC-008 – Performance Evaluation and Result Analysis at 10 cm.
- TC-013 – Performance Evaluation and Result Analysis at 20 cm.
- TC-018 – Performance Evaluation and Result Analysis at 40 cm.
- Experimental reception history records.
- FPGA transmitter and ESP32-S3 receiver configurations.
- Physical transmission setup photographs.
- CRC32 validation and RLNC recovery statistics.
- Web interface and TFT image reconstruction evidence.
- Reception time and effective throughput comparison charts.
- Timeout handling test evidence.


### Conclusion

The FPGA-based VLC system successfully demonstrated image transmission at distances of up to 40 cm and symbol rates of up to 57,600 baud.

The highest average effective throughput of 34.520 kbps was achieved at 20 cm and 57,600 baud, with an average reception time of 8.977 seconds.

The 38,400 baud configuration provided the most consistent overall performance across the evaluated transmission distances, maintaining an average effective throughput of approximately 23.3–23.5 kbps.

The implementation of 4B5B, NRZI, RLNC, CRC16, and CRC32 supported reliable data reconstruction and integrity verification under the evaluated experimental conditions.

The experimental results confirm the feasibility of the proposed VLC architecture while identifying opportunities for improving optical signal quality, synchronization, adaptive transmission, and error recovery efficiency.

## Reviewed comments

## Reviewed attachments


