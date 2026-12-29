**Fees per depot (November 2026, as recorded in parcels.csv)**

| Depot | Parcels | Total billed | At price list | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

**Fees that do not match the price list (8 parcels)**

Seven were overcharged by 45.80 in total. One was undercharged by 5.40.

- P-8261 (Aldgate): billed 17.20, should be 6.90 (standard, 4.1 kg)
- P-9099 (Aldgate): billed 14.20, should be 7.50 (express, 1.4 kg)
- P-3970 (Birkhaven): billed 14.20, should be 6.90 (standard, 2.9 kg)
- P-6495 (Birkhaven): billed 9.80, should be 4.50 (standard, 1.2 kg)
- P-9550 (Birkhaven): billed 17.20, should be 14.20 (standard, 18.1 kg)
- P-3310 (Birkhaven): billed 12.80, should be 6.90 (standard, 4.2 kg)
- P-4011 (Corran): billed 14.20, should be 6.90 (standard, 4.1 kg)
- P-8384 (Corran): billed 4.50, should be 9.90 (express, 3.0 kg), an undercharge

**Data problems to resolve before paying**

- **Duplicate parcel IDs:** P-3223 and P-4374 each appear twice with different depots, weights and fees. Both rows of each are included in the totals above. If they are duplicate entries, the totals will be lower, so these need confirming.
- **Delivery before pickup:** P-4692, P-6508 and P-6091 show a delivery date earlier than the pickup date. Their fees match the price list.

**Method:** Each fee was checked against the weight band (the smallest "up to" weight that covers the parcel's weight) and the parcel's service level. All weights are within the 20 kg maximum. The two input files were only read, not changed.