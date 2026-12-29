**Fees per depot (as recorded in parcels.csv, 160 deliveries):**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **Total** | **160** | **1,544.50** |

**Fees that don't match the price list: 8 parcels.** Each fee was checked against the weight band and service in tariff.csv.

| Parcel | Depot | Weight (kg) | Service | Charged | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 | standard | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | 1.4 | express | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | 2.9 | standard | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | 1.2 | standard | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | 18.1 | standard | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | 4.2 | standard | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | 4.1 | standard | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | 3.0 | express | 4.50 | 9.90 | -5.40 |

Overcharges total 45.80 and one undercharge is 5.40, so the net overcharge is 40.40. If these fees are corrected, the totals become Aldgate 558.00, Birkhaven 571.80 and Corran 374.30, for 1,504.10 overall.

**Other problems in the data (fees are not affected, but the records need checking):**
- **Duplicate parcel IDs:** P-3223 appears twice, for Birkhaven (8.8 kg) and Aldgate (11.2 kg). P-4374 also appears twice, for Aldgate (0.5 kg) and Birkhaven (19.5 kg). Each pair has different depots and weights, so I counted all four rows in the totals.
- **Impossible dates:** P-4692, P-6508 and P-6091 show delivery before pickup.
- **Wrong year:** P-8308 (Aldgate) and P-1361 (Corran) show 2062 dates instead of November 2026. They are included in the totals above. Removing them would reduce Aldgate by 6.90 and Corran by 14.20.

I did not change either file. The checks used the tariff bands as written: a parcel falls in the lowest band whose limit is at or above its weight. All parcels weigh 20 kg or less, so none are outside the price list.