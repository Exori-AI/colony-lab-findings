**Depot totals (as recorded in parcels.csv, 160 rows):**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | 160 | **1,544.50** |

**Fee check against tariff.csv:** 152 of 160 fees match the price list. Eight do not:

| Parcel | Depot | Service | Weight (kg) | Billed | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | standard | 4.1 | 17.20 | 6.90 | -10.30 |
| P-9099 | Aldgate | express | 1.4 | 14.20 | 7.50 | -6.70 |
| P-3970 | Birkhaven | standard | 2.9 | 14.20 | 6.90 | -7.30 |
| P-6495 | Birkhaven | standard | 1.2 | 9.80 | 4.50 | -5.30 |
| P-9550 | Birkhaven | standard | 18.1 | 17.20 | 14.20 | -3.00 |
| P-3310 | Birkhaven | standard | 4.2 | 12.80 | 6.90 | -5.90 |
| P-4011 | Corran | standard | 4.1 | 14.20 | 6.90 | -7.30 |
| P-8384 | Corran | express | 3.0 | 4.50 | 9.90 | +5.40 |

At tariff rates, the totals would be Aldgate 558.00, Birkhaven 571.80, Corran 374.30, and 1,504.10 overall. That is 40.40 less than recorded. Eight rows were overcharged and one was undercharged.

**Other problems in the data:**

- **Delivered before picked up:** P-4692 (picked 2026-11-07, delivered 2026-11-04, Aldgate), P-6508 (picked 2026-11-16, delivered 2026-11-11, Aldgate), P-6091 (picked 2026-11-19, delivered 2026-11-17, Birkhaven).
- **Wrong year (2062):** P-8308 (Aldgate, 2062-11-11 to 2062-11-12) and P-1361 (Corran, 2062-11-25 to 2062-11-27). These are probably 2026 typos.
- **Duplicate parcel IDs with different contents:**
  - P-3223 appears twice: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
  - P-4374 appears twice: Aldgate (0.5 kg, express, 7.50) and Birkhaven (19.5 kg, express, 17.20).

  Both pairs have the same pickup and delivery dates, so either they are duplicate billing or the IDs are mis-keyed. Each pair is charged twice, so the totals above include both rows of each.

The two files are unchanged.