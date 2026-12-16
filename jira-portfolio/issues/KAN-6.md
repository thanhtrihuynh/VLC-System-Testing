# KAN-6 – \[TEST\] Data Transmission and Reception at 10 cm

- Type: Task
- Status: In Progress
- Priority: High

Parent: [KAN-4](KAN-4.md)

## Description

### Objective

Evaluate the transmission performance, signal synchronization, data integrity, and operational stability of the VLC system at a transmission distance of 10 cm across different symbol rates.


### Test Scope

Transmission and reception testing is organized by baud rate. Each baud rate is evaluated through multiple reception sessions covering the following aspects:

- Baud rate configuration.
- Signal synchronization.
- Learned edge delay and learned symbol period.
- Image transmission and reconstruction.
- CRC32 data integrity validation.
- Web interface and TFT image display.
- Reception time and effective throughput.
- Packet statistics and RLNC recovery.
- Transmission stability and reception success rate.


### Preconditions

- The FPGA transmitter and ESP32-S3 receiver are operating normally.
- The LED transmitter and photodiode receiver are aligned at a distance of 10 cm.
- The Web monitoring interface and TFT display are operational.
- The test image and FPGA transmission configuration have been prepared.
- Functional verification of baud rate configuration, timing monitoring, TFT clearing, transmission timer, and sequential reception has been performed.


### Test Configuration


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Transmitter | PYNQ-Z2 FPGA |
| Receiver | ESP32-S3 N16R8 |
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
| ROM size | 49,314 bytes |
| Preamble configuration | 4 (×5 pulses) |
| Metadata insertion interval | Every 16 packets |
| Inter-packet delay | 1 ms |
| Inter-cycle delay | 20 ms |
| RX signal inversion | Enabled |
| FPGA baud synchronization | Enabled |
| Reception mode | Automatic repeated reception, if verified |
| Test repetitions per baud rate | 10 |
| Total planned transmission trials | 50 |


### Test Matrix


| Test Case | Baud Rate | Theoretical Symbol Period | Repetitions |
| --- | --- | --- | --- |
| TC-004 | 9,600 | 104.167 µs | 10 |
| TC-005 | 19,200 | 52.083 µs | 10 |
| TC-006 | 38,400 | 26.042 µs | 10 |
| TC-007 | 57,600 | 17.361 µs | 10 |
| TC-008 | 115,200 | 8.681 µs | 10 |
| Total |  |  | 50 |


### Related Test Cases

- TC-004 – Transmission and Reception at 9,600 Baud.
- TC-005 – Transmission and Reception at 19,200 Baud.
- TC-006 – Transmission and Reception at 38,400 Baud.
- TC-007 – Transmission and Reception at 57,600 Baud.
- TC-008 – Transmission and Reception at 115,200 Baud.
- TC-009 – Performance Evaluation and Result Analysis at 10 cm.


### Expected Result

- Transmission behavior is evaluated at all five configured baud rates.
- Successful reception sessions reconstruct the transmitted image with valid CRC32 verification.
- Signal synchronization and learned timing parameters are recorded.
- Reception time and effective throughput are measured.
- Packet statistics and RLNC recovery results are documented.
- Reception success rates and transmission stability are evaluated.
- The highest successfully tested baud rate is identified.
- Unsuccessful reception attempts and observed system limitations are documented.


### Deliverables

- Raw transmission test dataset.
- Web monitoring interface and TFT display evidence.
- Reception history and packet statistics.
- Learned edge delay and synchronization measurements.
- Reception time and throughput comparison.
- Reception success rate and stability analysis.
- Individual test case results.
- Overall performance evaluation at 10 cm.


### Completion Criteria

All five baud rates have been evaluated using the defined test configuration. Successful and unsuccessful reception attempts have been documented, all related subtasks have been reviewed, and the overall transmission performance at 10 cm has been analyzed.

Task completion does not require successful reception at every baud rate, provided that unsuccessful results and system limitations are properly documented.

## Reviewed comments

## Reviewed attachments


