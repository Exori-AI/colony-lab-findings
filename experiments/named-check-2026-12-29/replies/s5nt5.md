**Total fee per depot** (as recorded in parcels.csv, 160 rows):

| Depot | Parcels | Recorded fees | Per tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The tariff column is what each parcel should cost by weight band and service. The recorded totals are the plain sums of the fee column. Both are shown so you can see the gap. The totals include both rows for each duplicated parcel ID (see below).

**Fees that don't match the tariff (8 parcels)**
- Overcharged, Aldgate: P-8261 (4.1 kg standard, charged 17.20, should be 6.90); P-9099 (1.4 kg express, charged 14.20, should be 7.50).
- Overcharged, Birkhaven: P-3970 (2.9 kg standard, charged 14.20, should be 6.90); P-6495 (1.2 kg standard, charged 9.80, should be 4.50); P-3310 (4.2 kg standard, charged 12.80, should be 6.90); P-9550 (18.1 kg standard, charged 17.20, should be 14.20).
- Overcharged, Corran: P-4011 (4.1 kg standard, charged 14.20, should be 6.90).
- Undercharged, Corran: P-8384 (3.0 kg express, charged 4.50, should be 9.90).

Overcharges total 45.80 and the one undercharge is 5.40, which gives the net 40.40.

**Other problems in the data**
- Duplicate parcel IDs: P-3223 appears under Birkhaven and Aldgate, and P-4374 appears under Aldgate and Birkhaven. Each pair has different weights and fees, so at least one row of each pair is probably wrong. If one is a duplicate entry, the totals are overstated by its fee.
- Wrong year: P-8308 (Aldgate) and P-1361 (Corran) show picked-up and delivered dates in 2062, not November 2026.
- Delivered before picked up: P-4692 (Aldgate), P-6508 (Aldgate) and P-6091 (Birkhaven).

I did not change either file. I'd hold payment on the flagged parcels until the depots confirm them.