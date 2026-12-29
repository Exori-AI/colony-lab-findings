**Total fee per depot, November 2026**

| Depot | Parcels | As recorded in parcels.csv | Per tariff.csv | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The recorded fees are 40.40 higher than the tariff gives. The tariff figures recalculate every parcel from its weight band and service level. Both totals include the suspect rows listed below. Before paying, confirm whether to pay the recorded or the tariff amounts.

**Problems in the data**

1. **Fee does not match the tariff (8 parcels).** Seven are overcharged by 45.80 in total and one is undercharged by 5.40.
   - Overcharged: P-8261 (+10.30), P-3970 (+7.30), P-4011 (+7.30), P-9099 (+6.70), P-6495 (+5.30), P-3310 (+5.90), P-9550 (+3.00).
   - Undercharged: P-8384 (express, 3.0 kg, charged 4.50, should be 9.90).

2. **Duplicate parcel IDs with different depots, weights and fees.** Each ID appears twice, and both copies are counted in the totals.
   - P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
   - P-4374: Aldgate (0.5 kg, 7.50) and Birkhaven (19.5 kg, 17.20).
   - The four rows total 48.70. Only one copy of each ID can be real, so one of each pair may need removing.

3. **Delivered before picked up.**
   - P-4692 (picked up 2026-11-07, delivered 2026-11-04)
   - P-6508 (picked up 2026-11-16, delivered 2026-11-11)
   - P-6091 (picked up 2026-11-19, delivered 2026-11-17)

4. **Dates in 2062, not 2026.** These are probably typing errors, and both fall outside November 2026.
   - P-8308 (2062-11-11 to 2062-11-12)
   - P-1361 (2062-11-25 to 2062-11-27)

Nothing else was wrong: no blank fields, no weights above the tariff's 20 kg top band, and all other fees match the tariff. I did not change either file.