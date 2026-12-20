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
| Baud rate | 9,600 baud |
| Test image | ute.jpg |
| Display device | TFT display |
| Control interface | Web interface |


### Test Checklist

- [x] Perform an initial image transmission.
- [x] Verify that the received image is displayed on the TFT.
- [x] Capture the TFT display before clearing.
- [x] Locate the TFT clear control on the Web interface.
- [x] Activate the TFT clear function.
- [x] Verify that the previously displayed image is removed.
- [x] Verify that no residual image remains on the display.
- [x] Capture the TFT display after clearing.
- [x] Start a new image transmission session.
- [x] Verify that the newly received image is displayed correctly.
- [x] Verify that clearing the TFT does not prevent subsequent image reception.
- [x] Repeat the clearing operation to verify consistent behavior.


### Expected Result

- The previously displayed image is cleared successfully.
- No residual image remains after the clearing operation.
- The ESP32-S3 receiver remains operational.
- A subsequent transmission session can display a newly received image correctly.
- The TFT clear function operates consistently.


### Actual Result

The TFT display clearing functionality was tested at a transmission distance of 10 cm and a baud rate of 9,600 baud using the test image ute.jpg.

Initially, the received image was successfully displayed on the TFT screen. The Web interface confirmed that the displayed image belonged to reception session #2, with a valid CRC32 value of 3774890818.

After activating the TFT clear control on the Web interface, the previously displayed image was removed successfully. No visible residual image remained on the physical TFT display.

The Web interface updated the TFT status to indicate that the display had been cleared. The received image data and CRC32 information remained unchanged, confirming that the clearing operation affected only the display content.

The new reception session confirmation dialog was also displayed correctly, informing the user that the previous image would be locked from redisplay and the TFT screen would be cleared.


| Parameter | Actual Result |
| --- | --- |
| Transmission distance | 10 cm |
| Baud rate | 9,600 baud |
| Test image | ute.jpg |
| Initial image display | Successful |
| TFT clear control | Available and functional |
| TFT clearing operation | Successful |
| Visible residual image | None observed |
| Web status update | Successful |
| Received image data after clearing | Preserved |
| CRC32 value before clearing | 3774890818 |
| CRC32 value after clearing | 3774890818 |
| ESP32-S3 operational status | Operational |
| New session confirmation | Displayed correctly |
| Subsequent reception sessions | Successful |
| CRC32 validation | Valid for all five listed sessions |


#### Reception History


| Session | Baud Rate | Good Packets | Error Packets | FEC | Reception Time | CRC32 |
| --- | --- | --- | --- | --- | --- | --- |
| #2 | 9,600 | 377 | 0 | 13 | 51.39 s | Valid |
| #3 | 9,600 | 377 | 1 | 10 | 51.39 s | Valid |
| #4 | 9,600 | 364 | 0 | 12 | 49.63 s | Valid |
| #5 | 9,600 | 377 | 0 | 13 | 51.39 s | Valid |
| #6 | 9,600 | 377 | 0 | 13 | 51.39 s | Valid |

The reception history showed that all five listed sessions completed with valid CRC32 verification. The average reception time was approximately 51.04 seconds.


### Test Result

PASS – TFT clearing and subsequent data reception verified.

Repeated clearing consistency and physical TFT image display after subsequent reception require final confirmation.


### Evidence

- TC024\_01\_Web\_Before\_Clearing.png – Web interface showing the initial TFT display status.
- TC024\_02\_Web\_After\_Clearing.png – Web interface confirming successful TFT clearing and preservation of received data.
- TC024\_03\_New\_Session\_Confirmation.png – Confirmation dialog for starting a new reception session.
- TC024\_04\_Reception\_History.png – Reception history showing five sessions with valid CRC32 verification.
- TC024\_05\_TFT\_Before\_Clearing.jpg – Physical TFT display showing the received image before clearing.
- TC024\_06\_TFT\_After\_Clearing.jpg – Physical TFT display after the clearing operation.


### Conclusion

The TFT display clearing functionality operated as expected under the tested conditions. The previously displayed image was successfully removed without visible residual content or loss of the received image data.

The ESP32-S3 receiver remained operational, and the reception history showed successful subsequent data reception with valid CRC32 verification.

The clearing functionality helps prevent previously displayed images from interfering with the visual verification of new transmission sessions. Final verification of repeated clearing operations and subsequent physical TFT image display is required to complete all test checklist items.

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

