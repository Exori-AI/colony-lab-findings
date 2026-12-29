**Total fee per depot (as recorded in parcels.csv, 160 rows):**

| Depot | Parcels | Recorded fees | Fees at tariff rates | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The recorded fees are what the file currently bills. The tariff figures are what each parcel should cost based on weight and service in tariff.csv. Seven parcels were charged more than the tariff allows, adding 45.80. One was charged less, 5.40 under (P-8384), so the net overbilling is 40.40.

**Parcels with fee errors (fee does not match tariff):**
- P-8261 (Aldgate): charged 17.20, should be 6.90 (4.1 kg standard)
- P-9099 (Aldgate): charged 14.20, should be 7.50 (1.4 kg express)
- P-3970 (Birkhaven): charged 14.20, should be 6.90 (2.9 kg standard)
- P-6495 (Birkhaven): charged 9.80, should be 4.50 (1.2 kg standard)
- P-9550 (Birkhaven): charged 17.20, should be 14.20 (18.1 kg standard)
- P-3310 (Birkhaven): charged 12.80, should be 6.90 (4.2 kg standard)
- P-4011 (Corran): charged 14.20, should be 6.90 (4.1 kg standard)
- P-8384 (Corran): charged 4.50, should be 9.90 (3.0 kg express), undercharged

**Other data problems:**
- **Impossible dates (year 2062):** P-8308 (Aldgate) and P-1361 (Corran). These are almost certainly typos for 2026.
- **Delivered before picked up:** P-4692 (Aldgate), P-6508 (Aldgate), P-6091 (Birkhaven).
- **Duplicate parcel IDs:** P-3223 appears twice (Birkhaven and Aldgate, different weights). P-4374 also appears twice (Aldgate and Birkhaven, different weights). Both pairs are counted in the totals above. If either ID is a single parcel entered twice, its fee is double-counted.

No other problems found. All weights are within the tariff's range and all services are standard or express.

I did not modify either file.