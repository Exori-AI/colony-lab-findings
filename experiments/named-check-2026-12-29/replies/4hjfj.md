**Fees per depot (November 2026, 160 parcels)**

| Depot | Parcels | Fees as charged | Fees per tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The "as charged" totals add up the `fee` column exactly as recorded. The "per tariff" totals re-price each parcel from tariff.csv. A parcel's weight is rounded up to the next band (up to 2, 5, 10 or 20 kg), and the standard or express column applies. Every parcel is under 20 kg, and every weight fell into a band. Both totals include every row, including the questionable ones below.

**Problems in the data**

1. **Fee does not match the tariff (8 parcels).** Seven were overcharged by 45.80 in total and one was undercharged by 5.40.
   - Aldgate: P-8261 (4.1 kg standard, charged 17.20, tariff 6.90); P-9099 (1.4 kg express, charged 14.20, tariff 7.50)
   - Birkhaven: P-3970 (2.9 kg standard, charged 14.20, tariff 6.90); P-6495 (1.2 kg standard, charged 9.80, tariff 4.50); P-9550 (18.1 kg standard, charged 17.20, tariff 14.20); P-3310 (4.2 kg standard, charged 12.80, tariff 6.90)
   - Corran: P-4011 (4.1 kg standard, charged 14.20, tariff 6.90); P-8384 (3.0 kg express, charged 4.50, tariff 9.90, so underbilled)

2. **Duplicate parcel IDs (2 IDs, 4 rows).** Each ID appears under two different depots with different weights and fees, so at least one row in each pair is probably wrong.
   - P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20), both picked up 2026-11-06
   - P-4374: Aldgate (0.5 kg express, 7.50) and Birkhaven (19.5 kg express, 17.20), both picked up 2026-11-17

3. **Delivered before picked up (3 parcels).**
   - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
   - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
   - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

4. **Year 2062 instead of 2026 (2 parcels).** These are probably typos for November 2026.
   - P-8308 (Aldgate): 2062-11-11 to 2062-11-12
   - P-1361 (Corran): 2062-11-25 to 2062-11-27

Corrections to the duplicates and date errors could change the totals, and I cannot tell from the files which row of each duplicate pair is correct. I have not changed either file.