# KAN-16 – TC-024 – Verify TFT Clear Function

- Type: Subtask
- Status: To Do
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


