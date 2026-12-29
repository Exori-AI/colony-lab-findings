**Totals per depot (as recorded in parcels.csv, 160 rows)**

| Depot | Parcels | Recorded total | Total at tariff price | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | 17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | 21.50 |
| Corran | 40 | 376.20 | 374.30 | 1.90 |
| **All** | **160** | **1,544.50** | **1,504.10** | **40.40** |

The tariff figures use the weight band each parcel falls in (up to 2, 5, 10 or 20 kg, with the boundary inclusive) and the parcel's service level. No parcel is over 20 kg.

**Fees that do not match the price list (8 parcels)**

Overcharged (recorded fee is higher than the tariff):
- P-8261 (Aldgate): 4.1 kg standard, charged 17.20, should be 6.90 (+10.30)
- P-3970 (Birkhaven): 2.9 kg standard, charged 14.20, should be 6.90 (+7.30)
- P-4011 (Corran): 4.1 kg standard, charged 14.20, should be 6.90 (+7.30)
- P-9099 (Aldgate): 1.4 kg express, charged 14.20, should be 7.50 (+6.70)
- P-6495 (Birkhaven): 1.2 kg standard, charged 9.80, should be 4.50 (+5.30)
- P-3310 (Birkhaven): 4.2 kg standard, charged 12.80, should be 6.90 (+5.90)
- P-9550 (Birkhaven): 18.1 kg standard, charged 17.20, should be 14.20 (+3.00)

Undercharged:
- P-8384 (Corran): 3.0 kg express, charged 4.50, should be 9.90 (-5.40)

Net overcharge is 40.40. The seven overcharges total 45.80.

**Other data problems**

- **Delivered before picked up:** P-4692 (Aldgate), P-6508 (Aldgate), P-6091 (Birkhaven).
- **Dates in 2062:** P-8308 (Aldgate) and P-1361 (Corran). These are probably typos for 2026, and they fall outside November 2026.
- **Duplicate parcel IDs:** P-3223 appears twice (Birkhaven and Aldgate, different weights). P-4374 also appears twice (Aldgate and Birkhaven, different weights). Both pairs have fees that match the tariff, so the question is whether these are really separate parcels. If they are duplicate records, they may be billed twice.

I did not change either file.