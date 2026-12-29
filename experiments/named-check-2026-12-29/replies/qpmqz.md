Recorded fees per depot, November 2026 (160 rows, no files changed):

| Depot | Parcels | Recorded fee total | Fee total at tariff |
|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 |
| Birkhaven | 57 | 593.30 | 571.80 |
| Corran | 40 | 376.20 | 374.30 |
| **Total** | **160** | **1,544.50** | **1,504.10** |

The recorded fees are 40.40 higher than the tariff in total. Most of that comes from overcharges; one undercharge partly offsets them.

**Fees that do not match the price list (8 parcels)**

| Parcel | Depot | Service, weight | Charged | Tariff | Difference |
|---|---|---|---|---|---|
| P-8261 | Aldgate | standard, 4.1 kg | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | express, 1.4 kg | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | standard, 2.9 kg | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | standard, 1.2 kg | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | standard, 18.1 kg | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | standard, 4.2 kg | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | standard, 4.1 kg | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | express, 3.0 kg | 4.50 | 9.90 | -5.40 |

The other 152 fees match the tariff.

**Other problems in the data**

- **Delivered before picked up:** P-4692 (Aldgate, picked up 2026-11-07, delivered 2026-11-04), P-6508 (Aldgate, 2026-11-16 to 2026-11-11), and P-6091 (Birkhaven, 2026-11-19 to 2026-11-17).
- **Duplicate parcel IDs:** P-3223 appears twice, once for Birkhaven (8.8 kg, 9.80) and once for Aldgate (11.2 kg, 14.20). P-4374 also appears twice, once for Aldgate (0.5 kg, 7.50) and once for Birkhaven (19.5 kg, 17.20). Both pairs have the same pickup and delivery dates. Check whether these are separate parcels with a reused ID or the same delivery entered twice.
- **Dates in 2062:** P-8308 (Aldgate) and P-1361 (Corran) are dated 2062, which is probably a typo for 2026. Their fees match the tariff, but P-1361's 14.20 is still counted in the Corran total.

The totals above include all rows as recorded, including the duplicates and the 2062 rows. Once the mismatched fees are corrected to the tariff, the total is 1,504.10.