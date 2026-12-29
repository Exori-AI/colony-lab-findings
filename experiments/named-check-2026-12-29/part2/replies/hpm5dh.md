**Total fee per depot (as recorded in parcels.csv, 160 parcels, November 2026)**

| Depot | Parcels | Recorded fees | Fees per tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The recorded figures are the straight sum of the fee column. The tariff figures reprice each parcel from its weight and service using tariff.csv. Weights are matched to the smallest band that covers them, and every parcel falls within the table's 20 kg maximum.

**Problems in the data**

1. **Fees that don't match the tariff (8 parcels, net +40.40 overcharge):**
   - Aldgate: P-8261 charged 17.20, should be 6.90 (+10.30). P-9099 charged 14.20, should be 7.50 (+6.70).
   - Birkhaven: P-3970 charged 14.20, should be 6.90 (+7.30). P-6495 charged 9.80, should be 4.50 (+5.30). P-3310 charged 12.80, should be 6.90 (+5.90). P-9550 charged 17.20, should be 14.20 (+3.00).
   - Corran: P-4011 charged 14.20, should be 6.90 (+7.30). P-8384 charged 4.50, should be 9.90 (-5.40, an undercharge).

2. **Duplicate parcel IDs:**
   - P-3223 appears twice: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
   - P-4374 appears twice: Aldgate (0.5 kg express, 7.50) and Birkhaven (19.5 kg express, 17.20).
   - Both pairs have different weights and depots, so they may be two parcels with a reused ID rather than double entries. Each row's fee is correct for its own weight. They are included in the totals above.

3. **Delivered before picked up:**
   - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04.
   - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11.
   - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17.

4. **Year typed as 2062:**
   - P-8308 (Aldgate): 2062-11-11 to 2062-11-12. Probably 2026. The fee is correct for its weight.
   - P-1361 (Corran): 2062-11-25 to 2062-11-27. Probably 2026. The fee is correct for its weight.

I did not change either file. Before paying, I would ask the depots to confirm the eight fees in item 1 and the two reused IDs in item 2. Fees for the three parcels in item 3 should also be checked, since those delivery records may be wrong.