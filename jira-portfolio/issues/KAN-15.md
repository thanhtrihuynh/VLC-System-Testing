# KAN-15 – TC-023 – Verify Edge Delay Monitoring

- Type: Subtask
- Status: To Do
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
| Baud rate | 57,600 baud |
| Line coding | 4B5B + NRZI |
| Receiver | Photodiode module |
| Adjustment method | Receiver potentiometer |
| Monitoring parameter | Learned Edge Delay |
| Edge delay unit | According to firmware implementation |


### Test Checklist

- [ ] Access the ESP32-S3 Web monitoring interface.
- [ ] Locate the learned edge delay parameter.
- [ ] Record the initial photodiode receiver adjustment.
- [ ] Start image transmission.
- [ ] Verify that the receiver learns the edge delay during signal synchronization.
- [ ] Verify that the learned edge delay is displayed on the Web interface.
- [ ] Record the learned edge delay value and its unit.
- [ ] Adjust the photodiode receiver potentiometer gradually.
- [ ] Observe the learned edge delay after receiver adjustment.
- [ ] Verify that the displayed parameter corresponds to the current reception session.
- [ ] Restore or establish a working receiver adjustment.
- [ ] Verify successful image reception and CRC32 validation.
- [ ] Record the receiver adjustment and observed synchronization behavior.


### Expected Result

- The learned edge delay parameter is available on the Web interface.
- The displayed parameter is updated according to the receiver learning process.
- The parameter can be monitored during receiver adjustment.
- A suitable receiver adjustment supports successful signal synchronization and image reception.


### Actual Result

Pending execution.


| Parameter | Before Adjustment | After Adjustment |
| --- | --- | --- |
| Baud rate | TBD | TBD |
| Learned Edge Delay | TBD | TBD |
| Receiver adjustment | TBD | TBD |
| Synchronization status | TBD | TBD |
| Correct packets | TBD | TBD |
| Error packets | TBD | TBD |
| FEC counter | TBD | TBD |
| CRC32 validation | TBD | TBD |


### Test Result

NOT RUN


### Evidence

- Web interface showing the initial learned edge delay.
- Photograph of the photodiode receiver potentiometer.
- Web interface showing the learned edge delay after adjustment.
- Transmission statistics and received image.


### Conclusion

Pending test execution.

## Reviewed comments

## Reviewed attachments


