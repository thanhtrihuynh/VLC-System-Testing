# KAN-14 – TC-022 – Verify Baud Rate Configuration

- Type: Subtask
- Status: Done
- Priority: High

Parent: [KAN-9](KAN-9.md)

## Description

### Objective

Verify the baud rate configuration functionality and synchronization between the FPGA transmitter and ESP32-S3 receiver through the Web interface.


### Preconditions

- Test environment preparation has been completed.
- FPGA and ESP32-S3 are operating normally.
- The transmission distance is set to 10 cm.
- The Web interface is accessible.
- The FPGA baud synchronization connection is established.
- The original test image is available.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Initial baud rate | 57,600 baud |
| Additional baud rates | Supported firmware values |
| Line coding | 4B5B + NRZI |
| RX polarity inversion | Enabled |
| FPGA baud synchronization | Enabled |
| Test image | ute.jpg |


### Test Checklist

- [x] Access the Web configuration interface.
- [x] Verify the available baud rate options.
- [x] Select the initial baud rate of 57,600 baud.
- [x] Apply the baud rate configuration.
- [x] Verify that the FPGA and ESP32-S3 use compatible baud rate settings.
- [x] Start an image transmission session.
- [x] Verify successful receiver synchronization.
- [x] Verify CRC32 validation and received image integrity.
- [x] Change to another supported baud rate.
- [x] Apply the updated configuration.
- [x] Repeat the image transmission test.
- [x] Verify that the system operates correctly with the updated baud rate.


### Expected Result

- Baud rate settings can be changed successfully through the Web interface.
- The FPGA transmitter and ESP32-S3 receiver operate with compatible baud rate settings.
- The receiver successfully synchronizes with the transmitted signal.
- Image transmission is successful at the selected operating baud rates.
- The displayed baud rate corresponds to the applied configuration.


### Actual Result

Baud rate configuration testing was successfully performed at three representative symbol rates: 19,200, 38,400, and 57,600 baud.


#### Available Baud Rate Options

- 9,600 baud
- 19,200 baud
- 38,400 baud
- 57,600 baud
- 115,200 baud


#### Experimental Results


| Parameter | Run 01 | Run 02 (Retest) | Run 03 |
| --- | --- | --- | --- |
| Session ID | #1 | #4 | #3 |
| Configured baud rate | 57,600 | 38,400 | 19,200 |
| Correct packets | 361 | 366 | 377 |
| Error packets | 4 | 2 | 0 |
| FEC counter | 13 | 12 | 1 |
| Estimated cycle time (s) | 9.20 | 13.60 | 26.80 |
| Actual reception time (s) | 8.91 | 13.28 | 25.94 |
| Relative time difference | 3.15% | 2.35% | 3.21% |
| Throughput (kbps) | 34.78 | 23.33 | 11.95 |
| CRC32 validation | Valid | Valid | Valid |


#### Retest Record

An unexpected reception time of 9.04 seconds was initially recorded at 38,400 baud in session #2.

A subsequent test was conducted in session #4, resulting in a reception time of 13.28 seconds, which was consistent with the estimated transmission cycle time of 13.60 seconds.

The original observation was retained in the transmission history for traceability.


#### Observations

- The Web interface provides five selectable baud rate options.
- Three representative baud rate configurations were successfully tested.
- All four recorded reception sessions passed CRC32 validation.
- Complete reconstruction of 304 out of 304 required packets was observed in the 38,400 baud retest.
- No required packets remained missing after reconstruction.
- Higher configured baud rates resulted in shorter reception times and higher useful data throughput.
- The relative differences between estimated cycle times and selected reception times ranged from 2.35% to 3.21%.


### Test Result

PASS – Functional verification of the tested baud rate configurations.


### Evidence

- Available baud rate options.
- FPGA transmission generation parameters.
- ESP32-S3 baud rate configuration screenshots.
- Reception progress and packet maps.
- Transmission history.
- Retest results at 38,400 baud.

All supporting screenshots are provided in the Attachments section.


### Conclusion

The baud rate configuration functionality was successfully verified at 19,200, 38,400, and 57,600 baud based on the recorded reception results.

The VLC system demonstrated successful file reconstruction and CRC32 validation at all tested configurations.

The retest at 38,400 baud produced a reception time consistent with the estimated transmission cycle time.

The results support the functional operation of baud rate configuration and transmitter–receiver compatibility. Physical baud rate accuracy and maximum transmission performance remain subject to further testing.

## Reviewed comments

**Test Execution Summary – TC-022**

Baud rate configuration testing was performed at 19,200, 38,400, and 57,600 baud.

All three recorded reception sessions passed CRC32 validation.

An unexpected reception time was observed at 38,400 baud. Additional verification of FPGA baud rate synchronization and reception timing is required.

Supporting configuration screenshots and transmission records have been attached.

**Test Status:** In Review.

[embedded media; see approved attachments]
[embedded media; see approved attachments]

---

**Test Execution Completed – TC-022**

Baud rate configuration was verified at 19,200, 38,400, and 57,600 baud.

The unexpected reception time initially observed at 38,400 baud was investigated through a retest.

The retest achieved:

- Reception time: 13.28 s
- Required packets reconstructed: 304/304
- Missing packets after reconstruction: 0
- CRC32 validation: Valid
- Throughput: 23.33 kbps

All tested baud rate configurations demonstrated successful file reception according to the receiver statistics.

**Test Result:** PASS – Functional verification.

Supporting evidence has been attached.

---

## Reviewed attachments

- [TC-022\_Initial\_Baud\_57600.jpg](../evidence/KAN-14/10029_TC-022_Initial_Baud_57600.jpg)
  ![Evidence](../evidence/KAN-14/10029_TC-022_Initial_Baud_57600.jpg)
- [TC-022\_Updated\_Baud\_Rate\_19200\_2.jpg](../evidence/KAN-14/10032_TC-022_Updated_Baud_Rate_19200_2.jpg)
  ![Evidence](../evidence/KAN-14/10032_TC-022_Updated_Baud_Rate_19200_2.jpg)
- [TC-022\_Updated\_Baud\_Rate\_19200\_result.jpg](../evidence/KAN-14/10028_TC-022_Updated_Baud_Rate_19200_result.jpg)
  ![Evidence](../evidence/KAN-14/10028_TC-022_Updated_Baud_Rate_19200_result.jpg)
- [TC-022\_Updated\_Baud\_Rate\_19200\_transmission\_history.jpg](../evidence/KAN-14/10033_TC-022_Updated_Baud_Rate_19200_transmission_history.jpg)
  ![Evidence](../evidence/KAN-14/10033_TC-022_Updated_Baud_Rate_19200_transmission_history.jpg)
- [TC-022\_Updated\_Baud\_Rate\_19200.jpg](../evidence/KAN-14/10030_TC-022_Updated_Baud_Rate_19200.jpg)
  ![Evidence](../evidence/KAN-14/10030_TC-022_Updated_Baud_Rate_19200.jpg)
- [TC-022\_Updated\_Baud\_Rate\_38400\_2.jpg](../evidence/KAN-14/10026_TC-022_Updated_Baud_Rate_38400_2.jpg)
  ![Evidence](../evidence/KAN-14/10026_TC-022_Updated_Baud_Rate_38400_2.jpg)
- [TC-022\_Updated\_Baud\_Rate\_38400\_result.jpg](../evidence/KAN-14/10027_TC-022_Updated_Baud_Rate_38400_result.jpg)
  ![Evidence](../evidence/KAN-14/10027_TC-022_Updated_Baud_Rate_38400_result.jpg)
- [TC-022\_Updated\_Baud\_Rate\_38400\_result\_anomaly\_.jpg](../evidence/KAN-14/10024_TC-022_Updated_Baud_Rate_38400_result_anomaly_.jpg)
  ![Evidence](../evidence/KAN-14/10024_TC-022_Updated_Baud_Rate_38400_result_anomaly_.jpg)
- [TC-022\_Updated\_Baud\_Rate\_38400\_transmission\_history.jpg](../evidence/KAN-14/10034_TC-022_Updated_Baud_Rate_38400_transmission_history.jpg)
  ![Evidence](../evidence/KAN-14/10034_TC-022_Updated_Baud_Rate_38400_transmission_history.jpg)
- [TC-022\_Updated\_Baud\_Rate\_38400\_transmission\_history\_anomaly\_.jpg](../evidence/KAN-14/10023_TC-022_Updated_Baud_Rate_38400_transmission_history_anomaly_.jpg)
  ![Evidence](../evidence/KAN-14/10023_TC-022_Updated_Baud_Rate_38400_transmission_history_anomaly_.jpg)
- [TC-022\_Updated\_Baud\_Rate\_38400.jpg](../evidence/KAN-14/10031_TC-022_Updated_Baud_Rate_38400.jpg)
  ![Evidence](../evidence/KAN-14/10031_TC-022_Updated_Baud_Rate_38400.jpg)
- [the\_available\_baud\_rate\_options.jpg](../evidence/KAN-14/10025_the_available_baud_rate_options.jpg)
  ![Evidence](../evidence/KAN-14/10025_the_available_baud_rate_options.jpg)

