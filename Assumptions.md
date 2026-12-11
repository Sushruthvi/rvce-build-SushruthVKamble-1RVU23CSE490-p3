# Assumptions

Missing delivery timestamps: Shipments SF4001, SF4004, SF4005, SF4006, SF4007, SF4008, SF4012, SF4015, SF4017, SF4024, SF4025, SF4026 and SF4028 do not have a delivered_at timestamp. Since their promised delivery dates have already passed, I have considered these shipments as breached.

Promised delivery date falling on a holiday: December 6, 2026, is a holiday for the PNQ-HADP and BLR-KORA hubs. In such cases, I have extended the delivery deadline to the next day, December 7, at 11:59 PM. Based on this, SF4102, which was delivered on December 7 at 11:00 AM, is considered on time. However, SF4020, delivered on December 8 at 8:10 PM, is considered breached.

Deliveries made on holidays: SF4009 and SF4010 were delivered on December 6, even though it was a declared holiday. I have kept their original delivery timestamps without making any changes. SF4009 is considered on time, while SF4010 is considered breached.

Delivery at the exact deadline: SF4100 was delivered on December 3, 2026, at 11:59 PM, which is exactly the promised delivery time. I have considered it an on-time delivery since deliveries made at the exact deadline are included.

Inconsistent date format: The delivered_at value for SF4101 is recorded as 04/12/2026 18:30. Since the shipment was created on December 2, 2026, I have interpreted this as DD/MM/YYYY, meaning it was delivered on December 4 at 6:30 PM. Hence, it is considered on time.

Invalid promised delivery date: SF4103 has a promised delivery date of December 3, 2026, which is earlier than its creation date of December 4, 2026. Since this record has an invalid date, I have excluded it from the hub-level calculations and reported it separately.

Breach percentage: I have calculated the breach percentage for each hub using (Breached Shipments / Due Shipments) × 100. The hubs are sorted from highest to lowest breach percentage so that the hubs with the most delivery issues appear at the top.