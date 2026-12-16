# KAN-17 – TC-025 – Verify Transmission Timer

- Type: Subtask
- Status: Done
- Priority: High

Parent: [KAN-9](KAN-9.md)

## Description

### Objective

Verify the transmission timer functionality to ensure that the elapsed reception time is measured from the reception of the first packet until the completion of the reception session.


### Preconditions

- The FPGA transmitter and ESP32-S3 receiver are operating normally.
- The transmission distance is set to 10 cm.
- The Web monitoring interface is accessible.
- The transmission timer is available.
- The test image and transmission configuration have been prepared.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Transmission distance | 10 cm |
| Baud rate | 57,600 baud |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Timer start condition | First packet reception |
| Timer stop condition | Reception session completion |
| Time unit | Seconds |
| Test repetitions | 5 |


### Test Checklist

- [ ] Access the Web monitoring interface.
- [ ] Verify the initial timer value before reception.
- [ ] Start a new transmission session.
- [ ] Verify that timing starts when the first packet is received.
- [ ] Verify that the elapsed time increases during reception.
- [ ] Monitor the timer until the reception session is completed.
- [ ] Verify that the timer stops updating after completion.
- [ ] Record the final reception time.
- [ ] Compare the displayed reception time with an independent reference measurement, if available.
- [ ] Verify the recorded time in the transmission history.
- [ ] Start a subsequent reception session.
- [ ] Verify that a new timing measurement begins without accumulating the previous session time.
- [ ] Repeat the verification for five reception sessions.


### Expected Result

- The timer starts at the defined reception start event.
- The elapsed time increases during the reception session.
- The timer stops when reception is completed.
- The final displayed time is preserved after completion.
- The transmission history records the correct session time.
- Each new session has an independent timing measurement.


### Actual Result

Pending execution.


| Run | Web Timer (s) | Reference Time (s) | Difference (s) | Result |
| --- | --- | --- | --- | --- |
| 01 | TBD | TBD | TBD | NOT RUN |
| 02 | TBD | TBD | TBD | NOT RUN |
| 03 | TBD | TBD | TBD | NOT RUN |
| 04 | TBD | TBD | TBD | NOT RUN |
| 05 | TBD | TBD | TBD | NOT RUN |


### Test Result

NOT RUN


### Evidence

- Web interface before reception.
- Web interface during reception.
- Web interface after reception completion.
- Transmission history containing recorded session times.
- Reference timing measurement or timestamp log, if available.


### Conclusion

Pending test execution.

## Reviewed comments

## Reviewed attachments

- [TC025\_01\_Timer\_Before\_Reset.jpg](../evidence/KAN-17/10050_TC025_01_Timer_Before_Reset.jpg)
  ![Evidence](../evidence/KAN-17/10050_TC025_01_Timer_Before_Reset.jpg)
- [TC025\_02\_New\_Session\_Timer\_Reset.jpg](../evidence/KAN-17/10047_TC025_02_New_Session_Timer_Reset.jpg)
  ![Evidence](../evidence/KAN-17/10047_TC025_02_New_Session_Timer_Reset.jpg)
- [TC025\_03\_Timer\_Restart\_After\_Reset.jpg](../evidence/KAN-17/10049_TC025_03_Timer_Restart_After_Reset.jpg)
  ![Evidence](../evidence/KAN-17/10049_TC025_03_Timer_Restart_After_Reset.jpg)
- [TC025\_04\_Reception\_History.jpg](../evidence/KAN-17/10048_TC025_04_Reception_History.jpg)
  ![Evidence](../evidence/KAN-17/10048_TC025_04_Reception_History.jpg)

