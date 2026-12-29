**Totals per depot (as recorded in parcels.csv, November 2026, 160 rows)**

| Depot | Recorded fee total | Fee at tariff.csv rates | Difference |
|---|---|---|---|
| Aldgate | 575.00 | 558.00 | +17.00 |
| Birkhaven | 593.30 | 571.80 | +21.50 |
| Corran | 376.20 | 374.30 | +1.90 |
| **Total** | **1,544.50** | **1,504.10** | **+40.40** |

The recorded figures are what the file says. The tariff figures apply the price list to each parcel's weight band and service (standard or express). Net, the recorded fees are 40.40 higher than the tariff. That is 45.80 of overcharges, offset by one undercharge of 5.40.

**Fees that do not match the tariff (8 parcels)**
- P-8261 (Aldgate): standard, 4.1 kg, billed 17.20, should be 6.90
- P-9099 (Aldgate): express, 1.4 kg, billed 14.20, should be 7.50
- P-3970 (Birkhaven): standard, 2.9 kg, billed 14.20, should be 6.90
- P-6495 (Birkhaven): standard, 1.2 kg, billed 9.80, should be 4.50
- P-3310 (Birkhaven): standard, 4.2 kg, billed 12.80, should be 6.90
- P-9550 (Birkhaven): standard, 18.1 kg, billed 17.20, should be 14.20
- P-4011 (Corran): standard, 4.1 kg, billed 14.20, should be 6.90
- P-8384 (Corran): express, 3.0 kg, billed 4.50, should be 9.90 (this one is underbilled)

**Other data problems (fees on these match the tariff, but the records need checking)**
- Duplicate parcel IDs, each recorded at two depots with different weights:
  - P-3223: Birkhaven (8.8 kg) and Aldgate (11.2 kg)
  - P-4374: Aldgate (0.5 kg) and Birkhaven (19.5 kg)
- Delivered before picked up: P-4692, P-6508, P-6091
- Wrong year (2062 instead of 2026): P-8308 (Aldgate), P-1361 (Corran). These are included in the totals above.

I assumed each weight band includes its upper limit (for example, 2.0 kg falls in the 2 kg band), and that no other surcharges apply. No weight exceeds the 20 kg top band. I only read the two files and did not change them.