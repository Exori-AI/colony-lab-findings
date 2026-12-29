**Total billed: 1,544.50 across 160 parcels.** Eight fees don't match the tariff, which puts the net overcharge at 40.40. The corrected total would be 1,504.10.

| Depot | Parcels | Billed | Corrected to tariff |
|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 |
| Birkhaven | 57 | 593.30 | 571.80 |
| Corran | 40 | 376.20 | 374.30 |

**Fees that don't match the price list** (weights and services are from parcels.csv, rates from tariff.csv)

- P-8261 (Aldgate, standard, 4.1 kg): charged 17.20, tariff 6.90
- P-3970 (Birkhaven, standard, 2.9 kg): charged 14.20, tariff 6.90
- P-4011 (Corran, standard, 4.1 kg): charged 14.20, tariff 6.90
- P-9099 (Aldgate, express, 1.4 kg): charged 14.20, tariff 7.50
- P-6495 (Birkhaven, standard, 1.2 kg): charged 9.80, tariff 4.50
- P-9550 (Birkhaven, standard, 18.1 kg): charged 17.20, tariff 14.20
- P-3310 (Birkhaven, standard, 4.2 kg): charged 12.80, tariff 6.90
- P-8384 (Corran, express, 3.0 kg): charged 4.50, tariff 9.90. This one is undercharged.

**Other problems in the data**

- **Delivered before picked up:** P-4692 (Aldgate), P-6508 (Aldgate), P-6091 (Birkhaven).
- **Dates in 2062, outside November 2026:** P-8308 (Aldgate) and P-1361 (Corran). These are most likely year typos, and their fees are at tariff rates for their weights.
- **Duplicate parcel IDs with different details:**
  - P-3223 appears twice, once for Birkhaven (8.8 kg) and once for Aldgate (11.2 kg).
  - P-4374 appears twice, once for Aldgate (0.5 kg) and once for Birkhaven (19.5 kg), both express.
  - Both rows are billed, so one of each pair may be a mis-keyed ID.

Both input files were only read and are unchanged. The corrected figures assume the tariff bands are inclusive of their upper limit, which is consistent with every fee that does match.