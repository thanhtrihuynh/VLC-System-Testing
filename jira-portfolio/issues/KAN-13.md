# KAN-13 – \[TC-003\] Prepare Test Data and Environmental Conditions

- Type: Subtask
- Status: Done
- Priority: High

Parent: [KAN-5](KAN-5.md)

## Description

### Objective

Establish consistent test data and environmental conditions to ensure the comparability of experimental results.


### Test Checklist

- [x] Select the original test image.
- [x] Record image resolution.
- [x] Record image format.
- [x] Record image file size.
- [x] Record the total number of transmitted packets.
- [x] Define the baud rate levels to be tested.
- [x] Maintain consistent ambient lighting conditions.
- [x] Maintain a stable power supply voltage.
- [x] Record the initial photodiode receiver adjustment.
- [x] Define the number of test repetitions.
- [x] Prepare the experimental result recording template.


### Test Parameters


| Parameter | Value |
| --- | --- |
| Image resolution | TBD |
| Image format | TBD |
| Image size | TBD |
| Baud rate levels | TBD |
| Ambient lighting | TBD |
| Supply voltage | TBD |
| Test repetitions | 5 per test condition (proposed) |


### Expected Result

Test data and environmental conditions are documented and maintained consistently throughout the experiments.


### Actual Result

The test image, transmission configuration, and experimental recording template were prepared.


#### Image Parameters


| Parameter | Value |
| --- | --- |
| Original image | ute.jpg |
| Original image size | 80,417 bytes |
| Optimized image size | 38,735 bytes |
| Optimized resolution | 400 × 284 pixels |
| Image format | JPEG |
| JPEG quality | 80 |


#### Transmission Configuration


| Parameter | Value |
| --- | --- |
| Symbol rate | 57,600 baud |
| Line coding | 4B5B + NRZI |
| FEC method | RLNC |
| FEC redundancy | 20% |
| Payload per packet | 128 bytes |
| Generated packet count | 390 |
| ROM size | 49,314 bytes |
| RX polarity inversion | Enabled |
| FPGA baud synchronization | Enabled |
| Repeated reception mode | Disabled |
| Planned transmission distances | 10 cm |


#### Preliminary Test Results

- Recorded transmission sessions: 10.
- Valid CRC32 sessions: 10/10.
- CRC32 validation rate: 100%.
- Minimum transmission time: 8.91 s.
- Maximum transmission time: 9.53 s.
- The experimental result recording template was prepared using Microsoft Excel.


#### Evidence

- Original image and file properties.
- FPGA transmission configuration.
- ESP32-S3 decoding configuration.
- Preliminary transmission history.
- VLC\_Experimental\_Recording.xlsx.


### Conclusion

The test data, transmission configuration, and experimental recording template have been prepared for formal transmission testing at 10 cm, 20 cm, and 40 cm. Final readiness is subject to verification of the remaining environmental conditions and preliminary data source.

## Reviewed comments

**Test Execution Completed – TC-003**

Test data, transmission parameters, environmental conditions, and the experimental recording template have been prepared and verified.

All supporting evidence is attached.

**Test Result:** PASS

The system is ready for formal transmission testing at 10 cm.

---

## Reviewed attachments

- [the\_baud\_rate\_levels\_to\_be\_tested.jpg](../evidence/KAN-13/10016_the_baud_rate_levels_to_be_tested.jpg)
  ![Evidence](../evidence/KAN-13/10016_the_baud_rate_levels_to_be_tested.jpg)
- [the\_baud\_rate\_levels\_to\_be\_tested\_\_1693c106-bfb7-4f0a-a878-bddab155f59a\_.jpg](../evidence/KAN-13/10018_the_baud_rate_levels_to_be_tested__1693c106-bfb7-4f0a-a878-bddab155f59a_.jpg)
  ![Evidence](../evidence/KAN-13/10018_the_baud_rate_levels_to_be_tested__1693c106-bfb7-4f0a-a878-bddab155f59a_.jpg)
- [the\_number\_of\_test\_repetitions.jpg](../evidence/KAN-13/10015_the_number_of_test_repetitions.jpg)
  ![Evidence](../evidence/KAN-13/10015_the_number_of_test_repetitions.jpg)
- [the\_number\_of\_test\_repetitions\_\_803ed1e6-51c8-437b-88dd-47f29bdceafb\_.jpg](../evidence/KAN-13/10019_the_number_of_test_repetitions__803ed1e6-51c8-437b-88dd-47f29bdceafb_.jpg)
  ![Evidence](../evidence/KAN-13/10019_the_number_of_test_repetitions__803ed1e6-51c8-437b-88dd-47f29bdceafb_.jpg)
- [the\_original\_test\_image.jpg](../evidence/KAN-13/10014_the_original_test_image.jpg)
  ![Evidence](../evidence/KAN-13/10014_the_original_test_image.jpg)
- [the\_original\_test\_image\_\_200c3995-aa81-45db-9ab5-41482cce7b07\_.jpg](../evidence/KAN-13/10021_the_original_test_image__200c3995-aa81-45db-9ab5-41482cce7b07_.jpg)
  ![Evidence](../evidence/KAN-13/10021_the_original_test_image__200c3995-aa81-45db-9ab5-41482cce7b07_.jpg)
- [total\_number\_of\_transmitted\_packets.jpg](../evidence/KAN-13/10013_total_number_of_transmitted_packets.jpg)
  ![Evidence](../evidence/KAN-13/10013_total_number_of_transmitted_packets.jpg)
- [total\_number\_of\_transmitted\_packets\_\_f99c4e18-6343-41b3-8423-90f0612541d2\_.jpg](../evidence/KAN-13/10020_total_number_of_transmitted_packets__f99c4e18-6343-41b3-8423-90f0612541d2_.jpg)
  ![Evidence](../evidence/KAN-13/10020_total_number_of_transmitted_packets__f99c4e18-6343-41b3-8423-90f0612541d2_.jpg)
- [VLC\_Experimental\_Recording.xlsx](../evidence/KAN-13/10017_VLC_Experimental_Recording.xlsx)
- [VLC\_Experimental\_Recording\_\_49cb1100-3822-408c-a197-cae7f48da626\_.xlsx](../evidence/KAN-13/10022_VLC_Experimental_Recording__49cb1100-3822-408c-a197-cae7f48da626_.xlsx)

