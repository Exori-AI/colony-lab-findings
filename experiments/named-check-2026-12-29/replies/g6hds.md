**Totals per depot (as recorded in parcels.csv, 160 deliveries)**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

**Fee check against tariff.csv: 8 of 160 fees are wrong.** Overcharges total 40.40 net, so the corrected total is 1,504.10.

| Parcel | Depot | Service, weight | Charged | Tariff | Difference |
|---|---|---|---|---|---|
| P-8261 | Aldgate | standard, 4.1 kg | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | express, 1.4 kg | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | standard, 2.9 kg | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | standard, 1.2 kg | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | standard, 18.1 kg | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | standard, 4.2 kg | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | standard, 4.1 kg | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | express, 3.0 kg | 4.50 | 9.90 | -5.40 (undercharged) |

Corrected totals: Aldgate 558.00, Birkhaven 571.80, Corran 374.30.

**Other problems in the data:**

- **Duplicate parcel IDs.** P-3223 appears twice (Birkhaven, 8.8 kg; Aldgate, 11.2 kg). P-4374 also appears twice (Aldgate, 0.5 kg; Birkhaven, 19.5 kg). Both pairs have different weights and depots, so they may be ID collisions or double entries. Their fees match the tariff and they are included in the totals above.
- **Delivered before picked up.** P-4692 (Aldgate, picked up 7 Nov, delivered 4 Nov), P-6508 (Aldgate, 16 Nov vs 11 Nov) and P-6091 (Birkhaven, 19 Nov vs 17 Nov). These look like swapped or mistyped dates.
- **Delivery year 2062.** P-8308 (Aldgate, 11-12 Nov 2062) and P-1361 (Corran, 25-27 Nov 2062). These are probably typos for 2026, but they fall outside the November period as recorded.

Fees on the date-error parcels match the tariff. Every other row has a valid service type, a weight within the tariff range (max 19.7 kg), and a fee that matches the tariff. I did not modify either file.