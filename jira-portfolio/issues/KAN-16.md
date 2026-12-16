# KAN-16 – TC-024 – Verify TFT Clear Function

- Type: Subtask
- Status: Done
- Priority: Medium

Parent: [KAN-9](KAN-9.md)

## Description

### Objective

Verify the TFT display clearing functionality to ensure that previously received images do not interfere with the visual verification of subsequent transmission sessions.


### Preconditions

- The ESP32-S3 receiver and TFT display are operating normally.
- The Web interface is accessible.
- The transmission distance is set to 10 cm.
- A test image has been successfully received and displayed on the TFT.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Baud rate | 57,600 baud |
| Test image | ute.jpg |
| Display device | TFT display |
| Control interface | Web interface |


### Test Checklist

- [ ] Perform an initial image transmission.
- [ ] Verify that the received image is displayed on the TFT.
- [ ] Capture the TFT display before clearing.
- [ ] Locate the TFT clear control on the Web interface.
- [ ] Activate the TFT clear function.
- [ ] Verify that the previously displayed image is removed.
- [ ] Verify that no residual image remains on the display.
- [ ] Capture the TFT display after clearing.
- [ ] Start a new image transmission session.
- [ ] Verify that the newly received image is displayed correctly.
- [ ] Verify that clearing the TFT does not prevent subsequent image reception.
- [ ] Repeat the clearing operation to verify consistent behavior.


### Expected Result

- The previously displayed image is cleared successfully.
- No residual image remains after the clearing operation.
- The ESP32-S3 receiver remains operational.
- A subsequent transmission session can display a newly received image correctly.
- The TFT clear function operates consistently.


### Actual Result

Pending execution.


| Verification Item | Result |
| --- | --- |
| Initial image display | TBD |
| TFT clear operation | TBD |
| Residual image | TBD |
| Subsequent image reception | TBD |
| Subsequent image display | TBD |


### Test Result

NOT RUN


### Evidence

- TFT display before clearing.
- Web interface showing the TFT clear control.
- TFT display after clearing.
- TFT display after the subsequent image transmission.


### Conclusion

Pending test execution.

## Reviewed comments

## Reviewed attachments

- [TC024\_01\_Web\_Before\_Clearing.jpg](../evidence/KAN-16/10044_TC024_01_Web_Before_Clearing.jpg)
  ![Evidence](../evidence/KAN-16/10044_TC024_01_Web_Before_Clearing.jpg)
- [TC024\_02\_Web\_After\_Clearing.jpg](../evidence/KAN-16/10043_TC024_02_Web_After_Clearing.jpg)
  ![Evidence](../evidence/KAN-16/10043_TC024_02_Web_After_Clearing.jpg)
- [TC024\_03\_New\_Session\_Confirmation.jpg](../evidence/KAN-16/10046_TC024_03_New_Session_Confirmation.jpg)
  ![Evidence](../evidence/KAN-16/10046_TC024_03_New_Session_Confirmation.jpg)
- [TC024\_04\_Reception\_History.jpg](../evidence/KAN-16/10042_TC024_04_Reception_History.jpg)
  ![Evidence](../evidence/KAN-16/10042_TC024_04_Reception_History.jpg)
- [TC024\_05\_TFT\_Before\_Clearing.jpg](../evidence/KAN-16/10045_TC024_05_TFT_Before_Clearing.jpg)
  ![Evidence](../evidence/KAN-16/10045_TC024_05_TFT_Before_Clearing.jpg)
- [TC024\_06\_TFT\_After\_Clearing.jpg](../evidence/KAN-16/10041_TC024_06_TFT_After_Clearing.jpg)
  ![Evidence](../evidence/KAN-16/10041_TC024_06_TFT_After_Clearing.jpg)

