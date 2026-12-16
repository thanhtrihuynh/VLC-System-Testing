# KAN-15 – TC-023 – Verify Edge Delay Monitoring

- Type: Subtask
- Status: Done
- Priority: High

Parent: [KAN-9](KAN-9.md)

## Description

### Objective

Verify the learned edge delay monitoring functionality of the ESP32-S3 receiver and evaluate its usefulness in supporting photodiode receiver adjustment and signal synchronization.


### Preconditions

- The FPGA transmitter and ESP32-S3 receiver are operating normally.
- The transmission distance is set to 10 cm.
- The photodiode receiver is correctly connected.
- The Web monitoring interface is accessible.
- A known working baud rate is configured.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Baud rate | 9,600 baud |
| Line coding | 4B5B + NRZI |
| Receiver | Photodiode module |
| Adjustment method | Receiver potentiometer |
| Monitoring parameter | Learned Edge Delay |
| Edge delay unit | According to firmware implementation |


### Test Checklist

- [x] Access the ESP32-S3 Web monitoring interface.
- [x] Locate the learned edge delay parameter.
- [x] Start image transmission.
- [x] Verify that the receiver learns the edge delay during signal synchronization.
- [x] Verify that the learned edge delay is displayed on the Web interface.
- [x] Adjust the photodiode receiver potentiometer gradually.
- [x] Observe the learned edge delay after receiver adjustment.
- [x] Verify successful image reception and CRC32 validation.


### Expected Result

- The learned edge delay parameter is available on the Web interface.
- The displayed parameter is updated according to the receiver learning process.
- The parameter can be monitored during receiver adjustment.
- A suitable receiver adjustment supports successful signal synchronization and image reception.


### Actual Result

The ESP32-S3 Web monitoring interface was accessed successfully. The Learned Edge Delay parameter was available in the optical signal analysis section and displayed timing information obtained from the 4B5B/NRZI decoder.

The receiver successfully synchronized with the transmitted optical signal at 9,600 baud. The learned symbol period was consistent with the theoretical symbol period, and no dropped edges were reported in the monitoring buffer.


| Parameter | Actual Result |
| --- | --- |
| Transmission distance | 10 cm |
| Configured baud rate | 9,600 baud |
| Estimated baud rate | 9,600 baud |
| Theoretical symbol period | 104.167 µs |
| Learned symbol period | 104 µs |
| Learned Edge Delay | 9 µs |
| Symbol period deviation | 0.16% |
| Edge frequency | 5,942 edges/s |
| Dropped edges | 0 |
| Preamble lock count | 109 (cumulative) |
| Synchronization status | Successful |
| Line coding | 4B5B + NRZI |
| Received file | ute.jpg |
| File size | 38,735 bytes |
| Image resolution | 400 × 284 pixels |
| JPEG quality | 80 |
| Payload size | 128 bytes |
| RLNC redundancy | 20% |
| Received packets | 304/304 |
| Remaining missing packets | 0 |
| FEC recovered packets | 13 |
| Reception time | 51.3 s |
| Effective throughput | Approximately 6.04 kbps |
| Completion rate | 100% |
| CRC32 validation | Valid |
| Web image display | Successful |
| TFT image display | Successful |

The transmitted image was successfully reconstructed and displayed on both the Web monitoring interface and the physical TFT display. No visible image corruption was observed.

The Learned Edge Delay parameter provided timing feedback that could be used to support photodiode receiver potentiometer adjustment.


### Test Result

PASS – Learned Edge Delay monitoring, signal synchronization, image reception, CRC32 validation, and image display verified.

The effect of potentiometer adjustment on the learned edge delay requires additional documented observations.


### Evidence

- TC023\_01\_Web\_Interface.png – ESP32-S3 Web monitoring interface.
- TC023\_02\_Learned\_Edge\_Delay.png – Learned edge delay and synchronization parameters.
- TC023\_03\_Reception\_Statistics.png – Completed reception session and packet statistics.
- TC023\_04\_Transmission\_Configuration.png – Image and FPGA transmission configuration.
- TC023\_05\_Web\_Image\_Display.png – Successfully reconstructed image displayed on the Web interface.
- TC023\_06\_TFT\_Image\_Display.jpg – Physical VLC test setup and successfully displayed image on the TFT screen.


### Conclusion

The Learned Edge Delay monitoring functionality was successfully verified at 9,600 baud and a transmission distance of 10 cm.

The receiver achieved successful signal synchronization with a learned symbol period of 104 µs and a learned edge delay of 9 µs. All 304 required packets were available after reconstruction, including 13 packets recovered using FEC.

The reconstructed image passed CRC32 validation and was successfully displayed on both the Web interface and the TFT screen.

The monitoring functionality provides useful timing feedback for evaluating signal synchronization and supporting manual receiver adjustment. Further before-and-after measurements are required to quantify the effect of potentiometer adjustment.

## Reviewed comments

## Reviewed attachments

- [TC023\_01\_Web\_Interface.jpg](../evidence/KAN-15/10035_TC023_01_Web_Interface.jpg)
  ![Evidence](../evidence/KAN-15/10035_TC023_01_Web_Interface.jpg)
- [TC023\_02\_Learned\_Edge\_Delay.jpg](../evidence/KAN-15/10038_TC023_02_Learned_Edge_Delay.jpg)
  ![Evidence](../evidence/KAN-15/10038_TC023_02_Learned_Edge_Delay.jpg)
- [TC023\_03\_Reception\_Statistics.jpg](../evidence/KAN-15/10037_TC023_03_Reception_Statistics.jpg)
  ![Evidence](../evidence/KAN-15/10037_TC023_03_Reception_Statistics.jpg)
- [TC023\_04\_Transmission\_Configuration.jpg](../evidence/KAN-15/10036_TC023_04_Transmission_Configuration.jpg)
  ![Evidence](../evidence/KAN-15/10036_TC023_04_Transmission_Configuration.jpg)
- [TC023\_05\_Web\_Image\_Display.jpg](../evidence/KAN-15/10040_TC023_05_Web_Image_Display.jpg)
  ![Evidence](../evidence/KAN-15/10040_TC023_05_Web_Image_Display.jpg)
- [TC023\_06\_TFT\_Image\_Display.jpg](../evidence/KAN-15/10039_TC023_06_TFT_Image_Display.jpg)
  ![Evidence](../evidence/KAN-15/10039_TC023_06_TFT_Image_Display.jpg)

