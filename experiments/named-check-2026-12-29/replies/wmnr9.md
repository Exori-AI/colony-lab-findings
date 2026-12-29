Total recorded fees for November 2026 are **1,544.50** across 160 parcels. Eight fees don't match the price list, and the file has several data problems that should be checked before paying.

**Total fee per depot (as recorded in parcels.csv)**

| Depot | Parcels | Recorded total | Price-list total |
|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 |
| Birkhaven | 57 | 593.30 | 571.80 |
| Corran | 40 | 376.20 | 374.30 |
| **All depots** | **160** | **1,544.50** | **1,504.10** |

The recorded totals are 40.40 above the price list. The overcharge is 17.00 at Aldgate, 21.50 at Birkhaven and 1.90 at Corran.

**Fees that don't match the price list**

| Parcel | Depot | Weight (kg) | Service | Charged | Price list |
|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 | standard | 17.20 | 6.90 |
| P-9099 | Aldgate | 1.4 | express | 14.20 | 7.50 |
| P-3970 | Birkhaven | 2.9 | standard | 14.20 | 6.90 |
| P-6495 | Birkhaven | 1.2 | standard | 9.80 | 4.50 |
| P-9550 | Birkhaven | 18.1 | standard | 17.20 | 14.20 |
| P-3310 | Birkhaven | 4.2 | standard | 12.80 | 6.90 |
| P-4011 | Corran | 4.1 | standard | 14.20 | 6.90 |
| P-8384 | Corran | 3.0 | express | 4.50 | 9.90 |

Seven of the eight are overcharges. P-8384 is undercharged by 5.40.

**Data problems to check before paying**

- **Duplicate parcel IDs:** P-3223 and P-4374 each appear twice with different depots, weights and fees. Both rows are included in the totals above.
- **Delivered before picked up:** P-4692, P-6508 and P-6091.
- **Dates outside November 2026:** P-8308 and P-1361 are dated 2062. They are included in the totals above.

The price list is applied as the smallest weight band (2, 5, 10 or 20 kg) that covers the parcel's weight, using the column for its service type. All weights fall within the 20 kg maximum. I did not change either file.