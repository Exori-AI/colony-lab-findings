**Fee totals per depot (November 2026, all 160 rows as recorded; the file has no currency):**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

These totals include every flagged row below. I did not remove or correct anything, because the right answer depends on which record is real.

**Data problems to check before paying:**

1. **Duplicate parcel IDs, with different depots and weights.** Both rows of each pair are in the totals.
   - P-3223: Birkhaven (8.8 kg, fee 9.80) and Aldgate (11.2 kg, fee 14.20)
   - P-4374: Aldgate (0.5 kg, express, fee 7.50) and Birkhaven (19.5 kg, express, fee 17.20)

2. **Dates in 2062.** These are probably typos for 2026.
   - P-8308 (Aldgate, fee 6.90)
   - P-1361 (Corran, fee 14.20)

3. **Delivered before they were picked up.**
   - P-4692 (Aldgate, picked up 11-07, delivered 11-04, fee 4.50)
   - P-6508 (Aldgate, picked up 11-16, delivered 11-11, fee 14.20)
   - P-6091 (Birkhaven, picked up 11-19, delivered 11-17, fee 9.80)

4. **Fees that don't fit the rest of the file.** The folder has no rate card, so I inferred one from the other rows: standard is 4.50 up to 2 kg, 6.90 up to 5 kg, 9.80 up to 10 kg and 14.20 above that; express is 7.50, 9.90, 12.80 and 17.20 in the same bands. These are queries, not confirmed errors.
   - P-8261 (Aldgate, standard, 4.1 kg): 17.20, which is the top express rate
   - P-4011 (Corran, standard, 4.1 kg): 14.20
   - P-3970 (Birkhaven, standard, 2.9 kg): 14.20
   - P-6495 (Birkhaven, standard, 1.2 kg): 9.80
   - P-3310 (Birkhaven, standard, 4.2 kg): 12.80, a rate otherwise seen only on express
   - P-9550 (Birkhaven, standard, 18.1 kg): 17.20, while other standard parcels over 10 kg are 14.20
   - P-9099 (Aldgate, express, 1.4 kg): 14.20, while light express parcels are 7.50
   - P-8384 (Corran, express, 3.0 kg): 4.50, below the 9.90 charged for other express parcels in that weight range

The file is otherwise consistent: 152 of the 160 fees fit the pattern above.