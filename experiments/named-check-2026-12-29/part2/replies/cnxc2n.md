**Fees per depot (November 2026, 160 rows)**

| Depot | Fee as recorded | Fee per tariff | Difference |
|---|---|---|---|
| Aldgate (63 parcels) | 575.00 | 558.00 | +17.00 |
| Birkhaven (57 parcels) | 593.30 | 571.80 | +21.50 |
| Corran (40 parcels) | 376.20 | 374.30 | +1.90 |
| **Total** | **1,544.50** | **1,504.10** | **+40.40** |

"Fee per tariff" re-prices each parcel from tariff.csv using its weight band and service (standard or express). Every parcel weighs 20 kg or less, so all are covered.

**Fees that don't match the tariff (8 parcels, net 40.40 overcharged):**
- P-8261 (Aldgate): 4.1 kg standard, charged 17.20, should be 6.90 (+10.30)
- P-9099 (Aldgate): 1.4 kg express, charged 14.20, should be 7.50 (+6.70)
- P-3970 (Birkhaven): 2.9 kg standard, charged 14.20, should be 6.90 (+7.30)
- P-6495 (Birkhaven): 1.2 kg standard, charged 9.80, should be 4.50 (+5.30)
- P-3310 (Birkhaven): 4.2 kg standard, charged 12.80, should be 6.90 (+5.90)
- P-9550 (Birkhaven): 18.1 kg standard, charged 17.20, should be 14.20 (+3.00)
- P-4011 (Corran): 4.1 kg standard, charged 14.20, should be 6.90 (+7.30)
- P-8384 (Corran): 3.0 kg express, charged 4.50, should be 9.90 (-5.40, undercharged)

**Other data problems:**
- **Duplicate parcel IDs, each listed under two depots with different weights:**
  - P-3223: Birkhaven (8.8 kg) and Aldgate (11.2 kg)
  - P-4374: Aldgate (0.5 kg) and Birkhaven (19.5 kg)

  A parcel can only belong to one depot, so one row of each pair is probably wrong. Both rows are included in the totals above. Confirm which depot each parcel belongs to before paying either row.
- **Delivery dated before pickup:** P-4692 (Aldgate), P-6508 (Aldgate), P-6091 (Birkhaven). The fees for these are correct per the tariff, but the dates are not.
- **Year 2062 instead of 2026:** P-8308 (Aldgate, 2062-11-11 to 2062-11-12) and P-1361 (Corran, 2062-11-25 to 2062-11-27). These look like typos. The fees are correct per the tariff.

No blank fields or out-of-range weights were found. Neither input file was modified.