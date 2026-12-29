**Fee totals per depot (November 2026, 160 rows)**

| Depot | Parcels | Total as recorded | Total at tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The "as recorded" figures are the sums of the `fee` column. The "at tariff" figures recompute each fee from `weight_kg`, `service` and `tariff.csv`, using the lowest weight band that covers the parcel. The difference is entirely due to the fee mismatches below. Please check these before paying the recorded total.

**Fees that do not match the tariff (8 parcels)**
- P-8261 (Aldgate): standard, 4.1 kg, charged 17.20, tariff 6.90
- P-9099 (Aldgate): express, 1.4 kg, charged 14.20, tariff 7.50
- P-3970 (Birkhaven): standard, 2.9 kg, charged 14.20, tariff 6.90
- P-6495 (Birkhaven): standard, 1.2 kg, charged 9.80, tariff 4.50
- P-9550 (Birkhaven): standard, 18.1 kg, charged 17.20 (express rate), tariff 14.20
- P-3310 (Birkhaven): standard, 4.2 kg, charged 12.80 (express rate), tariff 6.90
- P-4011 (Corran): standard, 4.1 kg, charged 14.20, tariff 6.90
- P-8384 (Corran): express, 3.0 kg, charged 4.50, tariff 9.90 (undercharged)

Six of these are overcharges totalling 45.80. P-8384 is an undercharge of 5.40.

**Other data problems**
- **Duplicate parcel IDs:** P-3223 appears for Birkhaven (8.8 kg) and Aldgate (11.2 kg). P-4374 appears for Aldgate (0.5 kg) and Birkhaven (19.5 kg). Both pairs have different weights and depots, so they may be reused IDs or one may be a duplicate entry. I included all four rows in the totals. If one row in each pair is a duplicate, the bill would fall by 9.80 or 14.20 for P-3223 and by 7.50 or 17.20 for P-4374, depending on which row is wrong.
- **Delivered before picked up:** P-4692 (picked up 7 Nov, delivered 4 Nov), P-6508 (16 Nov, delivered 11 Nov), P-6091 (19 Nov, delivered 17 Nov). Their fees match the tariff.
- **Wrong year:** P-8308 and P-1361 have dates in 2062 (for example, picked up 2062-11-11). These are probably typos for 2026. Their fees match the tariff, and I included them in the totals.

I did not modify either file.