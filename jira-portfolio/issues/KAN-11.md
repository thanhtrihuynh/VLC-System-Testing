# KAN-11 – \[TC-001\] Verify FPGA and ESP32-S3 Hardware Operation

- Type: Subtask
- Status: Done
- Priority: High

Parent: [KAN-5](KAN-5.md)

## Description

### Objective

Verify the operational status of the FPGA transmitter and ESP32-S3 receiver before conducting VLC transmission tests.


### Preconditions

- FPGA firmware is programmed successfully.
- ESP32-S3 firmware is uploaded successfully.
- All hardware components are connected.


### Test Checklis

- [x] Verify the power supply of the FPGA.
- [x] Verify the power supply of the ESP32-S3.

- [x] Verify LED transmitter operation.

- [x] Verify photodiode receiver operation.
- [x] Verify TFT display operation.

- [x] Verify the accessibility of the Web interface.

- [x] Verify FPGA firmware programming.


### Actual Result

All hardware components were successfully verified.

- The FPGA transmitter operates correctly.
- The ESP32-S3 receiver operates correctly.
- The LED transmitter and photodiode receiver function as expected.
- The TFT display operates normally.
- The Web interface is accessible.
- Baud rate configuration functions correctly.


### Test Result

**PASS**


### Evidence

- FPGA power supply and operation.
- ESP32-S3 power supply and operation.
- VLC hardware setup.
- TFT display operation.
- Web interface operation.

Supporting photographs and screenshots are provided in the Attachments section.


### Conclusion

The hardware verification test was completed successfully. The VLC system is ready for subsequent transmission experiments.

## Reviewed comments

Test execution completed.

Test Case: TC-001
Result: PASS

All hardware verification criteria have been satisfied. Supporting evidence has been uploaded to the Attachments section.

The system is ready for the next testing phase.

---

## Reviewed attachments

- [FPGA\_firmware\_programming.jpg](../evidence/KAN-11/10007_FPGA_firmware_programming.jpg)
  ![Evidence](../evidence/KAN-11/10007_FPGA_firmware_programming.jpg)
- [LED\_transmitter\_operation.jpg](../evidence/KAN-11/10003_LED_transmitter_operation.jpg)
  ![Evidence](../evidence/KAN-11/10003_LED_transmitter_operation.jpg)
- [photodiode\_receiver\_operation.jpg](../evidence/KAN-11/10009_photodiode_receiver_operation.jpg)
  ![Evidence](../evidence/KAN-11/10009_photodiode_receiver_operation.jpg)
- [power\_supply\_of\_the\_ESP32-S3.jpg](../evidence/KAN-11/10004_power_supply_of_the_ESP32-S3.jpg)
  ![Evidence](../evidence/KAN-11/10004_power_supply_of_the_ESP32-S3.jpg)
- [power\_supply\_of\_the\_FPGA.jpg](../evidence/KAN-11/10008_power_supply_of_the_FPGA.jpg)
  ![Evidence](../evidence/KAN-11/10008_power_supply_of_the_FPGA.jpg)
- [TFT\_display\_operation.jpg](../evidence/KAN-11/10006_TFT_display_operation.jpg)
  ![Evidence](../evidence/KAN-11/10006_TFT_display_operation.jpg)
- [the\_accessibility\_of\_the\_Web\_interface.jpg](../evidence/KAN-11/10005_the_accessibility_of_the_Web_interface.jpg)
  ![Evidence](../evidence/KAN-11/10005_the_accessibility_of_the_Web_interface.jpg)

