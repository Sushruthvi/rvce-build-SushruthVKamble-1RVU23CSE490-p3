# Assumptions

The analysis is based on `p3_shipments.csv` and `p3_holidays.txt`, using **December 8, 2026** as the report date. The duplicate file `p3_shipments (1).csv` has been ignored.

- **Missing delivery timestamps:** Shipments SF4001, SF4004, SF4005, SF4006, SF4007, SF4008, SF4012, SF4015, SF4017, SF4024, SF4025, SF4026 and SF4028 do not have a `delivered_at` timestamp. Since their promised delivery dates have already passed, they have been treated as breached.

- **Promised delivery date falling on a holiday:** December 6, 2026, is a holiday for the PNQ-HADP and BLR-KORA hubs. For shipments promised on this date, the deadline has been extended to December 7, 2026, at 11:59 PM. Based on this, SF4102, delivered on December 7 at 11:00 AM, is considered on time, whereas SF4020, delivered on December 8 at 8:10 PM, is considered breached.

- **Deliveries made on holidays:** SF4009 and SF4010 were delivered on December 6, despite it being a declared holiday. Their actual delivery timestamps have been retained without any adjustments. SF4009 is considered on time, while SF4010 is marked as breached.

- **Delivery at the exact deadline:** SF4100 was delivered on December 3, 2026, at 11:59 PM, which exactly matches its promised delivery time. It is therefore counted as an on-time delivery.

- **Inconsistent date format:** The `delivered_at` value for SF4101 is recorded as `04/12/2026 18:30`. Since the shipment was created on December 2, 2026, this has been interpreted in DD/MM/YYYY format, making the delivery date December 4, 2026, at 6:30 PM. The shipment is considered on time.

- **Invalid promised delivery date:** SF4103 has a promised delivery date of December 3, 2026, which is earlier than its creation date of December 4, 2026. Since this is an invalid record, it has been excluded from the hub-level calculations and reported separately.

- **Breach percentage:** The breach percentage for each hub is calculated as `(Breached Shipments / Due Shipments) × 100` and rounded to one decimal place. The hubs are then sorted in descending order of breach percentage, placing the worst-performing hubs at the top.
