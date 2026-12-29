**Totals per depot** (as recorded in parcels.csv, 160 rows, 158 unique parcel IDs)

| Depot | Recorded total | Total at tariff prices | Difference |
|---|---|---|---|
| Aldgate | 575.00 | 558.00 | -17.00 |
| Birkhaven | 593.30 | 571.80 | -21.50 |
| Corran | 376.20 | 374.30 | -1.90 |
| **All depots** | **1,544.50** | **1,504.10** | **-40.40** |

Tariff-price totals are my recalculation from the weight bracket (up to and including 2, 5, 10, 20 kg) and the service column. All weights are within the 20 kg bracket, so no weight falls outside the tariff.

**Fees that do not match the price list (8 parcels)**

| Parcel | Depot | Weight kg | Service | Charged | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 | standard | 17.20 | 6.90 | over by 10.30 |
| P-9099 | Aldgate | 1.4 | express | 14.20 | 7.50 | over by 6.70 |
| P-3970 | Birkhaven | 2.9 | standard | 14.20 | 6.90 | over by 7.30 |
| P-6495 | Birkhaven | 1.2 | standard | 9.80 | 4.50 | over by 5.30 |
| P-9550 | Birkhaven | 18.1 | standard | 17.20 | 14.20 | over by 3.00 |
| P-3310 | Birkhaven | 4.2 | standard | 12.80 | 6.90 | over by 5.90 |
| P-4011 | Corran | 4.1 | standard | 14.20 | 6.90 | over by 7.30 |
| P-8384 | Corran | 3.0 | express | 4.50 | 9.90 | under by 5.40 |

Overcharges total 48.80 and the one undercharge is 5.40, for a net overcharge of 40.40.

**Other problems in the data**

- **Duplicate parcel IDs:** P-3223 appears twice (Birkhaven, 8.8 kg, 9.80; Aldgate, 11.2 kg, 14.20). P-4374 also appears twice (Aldgate, 0.5 kg, 7.50; Birkhaven, 19.5 kg, 17.20). Each row's fee matches the tariff for its own weight, but both rows are in the totals above. If a parcel was billed once, the depot total is too high by the smaller amount.
- **Delivered before picked up:** P-4692 (picked 2026-11-07, delivered 2026-11-04, Aldgate), P-6508 (picked 2026-11-16, delivered 2026-11-11, Aldgate), P-6091 (picked 2026-11-19, delivered 2026-11-17, Birkhaven).
- **Wrong year, 2062:** P-8308 (Aldgate) and P-1361 (Corran). Both are almost certainly typos for 2026. Their fees are correct for their weights, and they are included in the totals above.

I did not modify either file.