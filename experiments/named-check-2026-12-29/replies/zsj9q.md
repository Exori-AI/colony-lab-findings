**Fees per depot (as billed in parcels.csv)**

| Depot | Parcels | Total billed | Total per price list |
|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 |
| Birkhaven | 57 | 593.30 | 571.80 |
| Corran | 40 | 376.20 | 374.30 |
| **All** | **160** | **1,544.50** | **1,504.10** |

The billed total is 40.40 higher than the price list gives. Aldgate is over by 17.00, Birkhaven by 21.50, and Corran by 1.90 net.

**Fees that don't match the price list (8 parcels)**

Overcharged:
- P-8261 (Aldgate): billed 17.20, should be 6.90
- P-3970 (Birkhaven): billed 14.20, should be 6.90
- P-4011 (Corran): billed 14.20, should be 6.90
- P-9099 (Aldgate): billed 14.20, should be 7.50
- P-6495 (Birkhaven): billed 9.80, should be 4.50
- P-9550 (Birkhaven): billed 17.20, should be 14.20
- P-3310 (Birkhaven): billed 12.80, should be 6.90

Undercharged:
- P-8384 (Corran): billed 4.50, should be 9.90

**Data problems to check (I did not change anything)**
- Two parcel IDs appear twice, each with different depots and weights: P-3223 (Birkhaven and Aldgate) and P-4374 (Aldgate and Birkhaven). I counted all four rows as separate deliveries. If either pair is a duplicate entry, the totals change.
- Three parcels show delivery before pickup: P-4692 (picked up 2026-11-07, delivered 2026-11-04), P-6508 (11-16 and 11-11), and P-6091 (11-19 and 11-17).

**Method:** Each parcel's weight was matched to the smallest weight band in tariff.csv that covers it (up to and including 2, 5, 10 or 20 kg), and the standard or express rate was applied. All weights fall within the 20 kg maximum.