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
| Baud rate | 9,600 baud |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Timer start condition | First packet reception |
| Timer stop condition | Reception session completion |
| Time unit | Seconds |
| Test repetitions | 5 |


### Test Checklist

- [x] Access the Web monitoring interface.
- [x] Verify the initial timer value before reception.
- [x] Start a new transmission session.
- [x] Verify that timing starts when the first packet is received.
- [x] Verify that the elapsed time increases during reception.
- [x] Monitor the timer until the reception session is completed.
- [x] Verify that the timer stops updating after completion.
- [x] Record the final reception time.
- [x] Verify the recorded time in the transmission history.
- [x] Start a subsequent reception session.
- [x] Verify that a new timing measurement begins without accumulating the previous session time.
- [x] Repeat the verification for five reception sessions.


### Expected Result

- The timer starts at the defined reception start event.
- The elapsed time increases during the reception session.
- The timer stops when reception is completed.
- The final displayed time is preserved after completion.
- The transmission history records the correct session time.
- Each new session has an independent timing measurement.


### Actual Result

The transmission timer functionality was tested at a transmission distance of 10 cm and a baud rate of 9,600 baud using the optimized image ute.jpg with a size of 38,735 bytes.

During the initial reception session, the elapsed reception time reached 14.1 seconds. A new reception session was then requested through the Web interface.

After the new session request, the packet counter was reset to zero, and the timer returned to its inactive state (—). When data reception resumed, the timer started a new measurement and displayed an elapsed time of 6.6 seconds.

This confirmed that the timer was reset correctly and that the elapsed reception time was not accumulated across reception sessions.


| Parameter | Actual Result |
| --- | --- |
| Transmission distance | 10 cm |
| Baud rate | 9,600 baud |
| Test image | ute.jpg |
| Optimized image size | 38,735 bytes |
| Elapsed time before reset | 14.1 s |
| Timer state after reset | Inactive (—) |
| Packet counter after reset | 0 |
| Elapsed time in new session | 6.6 s |
| Timer reset | Successful |
| Timer restart | Successful |
| Time accumulation across sessions | None observed |
| Independent session timing | Verified |
| Transmission history recording | Successful |


#### Reception History


| Session | Baud Rate | Good Packets | Error Packets | FEC | Reception Time | CRC32 |
| --- | --- | --- | --- | --- | --- | --- |
| #7 | 9,600 | 378 | 0 | 0 | 51.50 s | Valid |
| #8 | 9,600 | 377 | 0 | 10 | 51.39 s | Valid |
| #9 | 9,600 | 377 | 0 | 13 | 51.39 s | Valid |
| #10 | 9,600 | 364 | 0 | 12 | 49.63 s | Valid |
| #11 | 9,600 | 377 | 1 | 13 | 51.39 s | Valid |


#### Statistical Summary


| Metric | Result |
| --- | --- |
| Recorded sessions | 5 |
| Average reception time | 51.06 s |
| Minimum reception time | 49.63 s |
| Maximum reception time | 51.50 s |
| Sample standard deviation | 0.80 s |
| Time range | 1.87 s |
| Valid CRC32 sessions | 5/5 |


### Test Result

PARTIALLY VERIFIED

Timer reset, timer restart, independent session timing, elapsed time monitoring, and reception history recording were successfully verified.

The exact first-packet start condition and timer stability after reception completion require additional confirmation.


### Evidence

- TC025\_01\_Timer\_Before\_Reset.png – Initial reception session showing an elapsed time of 14.1 seconds.
- TC025\_02\_New\_Session\_Timer\_Reset.png – New reception session request, showing the reset packet counter and inactive timer state.
- TC025\_03\_Timer\_Restart\_After\_Reset.png – New reception session showing an independent elapsed time of 6.6 seconds.
- TC025\_04\_Reception\_History.png – Five recorded reception sessions with individual reception times and valid CRC32 results.


### Conclusion

The transmission timer successfully reset when a new reception session was requested and restarted when data reception resumed.

The observed results confirmed that reception time was measured independently for each session without accumulating elapsed time from previous sessions.

The transmission history displayed five reception sessions with an average reception time of 51.06 seconds and valid CRC32 verification in all five sessions.

The timer functionality supports reception performance monitoring and provides independent timing measurements for subsequent transmission sessions.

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

