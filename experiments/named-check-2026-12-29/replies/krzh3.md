**Fees per depot (as recorded in parcels.csv, 160 rows)**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **Total** | **160** | **1,544.50** |

**Fees that don't match the price list: 8 parcels**

The price list is applied by weight band (the smallest band that covers the parcel's weight) and service type.

| Parcel | Depot | Weight | Service | Charged | Price list | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 kg | standard | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | 1.4 kg | express | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | 2.9 kg | standard | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | 1.2 kg | standard | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | 18.1 kg | standard | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | 4.2 kg | standard | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | 4.1 kg | standard | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | 3.0 kg | express | 4.50 | 9.90 | -5.40 |

Seven parcels were overcharged and one was undercharged. Net, the bill is 40.40 higher than the price list. At list prices the totals would be Aldgate 558.00, Birkhaven 571.80 and Corran 374.30, for 1,504.10 overall.

**Other problems in the data (please check before paying)**

- **Duplicate parcel IDs with different details.** P-3223 appears twice (Birkhaven, 8.8 kg, 9.80; and Aldgate, 11.2 kg, 14.20). P-4374 also appears twice (Aldgate, 0.5 kg, 7.50; and Birkhaven, 19.5 kg, 17.20). I included all four rows in the totals above. Leaving out both IDs would give Aldgate 553.30, Birkhaven 566.30 and Corran 376.20, for 1,495.80.
- **Wrong year.** P-8308 and P-1361 have pickup and delivery dates in 2062, probably a typo for 2026. Their fees match the price list.
- **Delivered before picked up.** P-4692, P-6508 and P-6091 show a delivery date earlier than the pickup date. Their fees match the price list.

The price list ends at 20 kg. No parcel is heavier than 19.7 kg, so every parcel is covered. I did not change either file.