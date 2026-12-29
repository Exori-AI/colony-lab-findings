**Totals per depot (November 2026, 160 parcels)**

| Depot | Parcels | Billed (sum of fee column) | At inferred rates | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **All** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

I don't have the official price list, so the "at inferred rates" column is reconstructed from the data. 152 of 160 rows match this schedule exactly, and the fee is the same across all three depots, so depot does not affect price:

- Standard: up to 2 kg 4.50; over 2 to 5 kg 6.90; over 5 to 10 kg 9.80; over 10 kg 14.20
- Express: up to 2 kg 7.50; over 2 to 5 kg 9.90; over 5 to 10 kg 12.80; over 10 kg 17.20

The exact weight cut-offs are inferred, not confirmed.

**Parcels billed at the wrong fee (8)**

- P-8261 (Aldgate): standard, 4.1 kg, billed 17.20, should be 6.90 (+10.30)
- P-3970 (Birkhaven): standard, 2.9 kg, billed 14.20, should be 6.90 (+7.30)
- P-4011 (Corran): standard, 4.1 kg, billed 14.20, should be 6.90 (+7.30)
- P-9099 (Aldgate): express, 1.4 kg, billed 14.20, should be 7.50 (+6.70)
- P-6495 (Birkhaven): standard, 1.2 kg, billed 9.80, should be 4.50 (+5.30)
- P-3310 (Birkhaven): standard, 4.2 kg, billed 12.80, should be 6.90 (+5.90)
- P-9550 (Birkhaven): standard, 18.1 kg, billed 17.20, should be 14.20 (+3.00)
- P-8384 (Corran): express, 3.0 kg, billed 4.50, should be 9.90 (-5.40, underbilled)

Seven are overcharged by 45.80 in total and one is underbilled by 5.40.

**Other problems in the data**

- Duplicate parcel IDs: P-3223 appears twice (Birkhaven, 8.8 kg, and Aldgate, 11.2 kg), and P-4374 appears twice (Aldgate, 0.5 kg, and Birkhaven, 19.5 kg). Each pair has different depots, weights and fees, so either the IDs are reused or one row is mis-keyed. Both rows of each pair are included in the totals above.
- Delivered before picked up: P-4692 (Aldgate, picked 2026-11-07, delivered 2026-11-04), P-6508 (Aldgate, 2026-11-16 and 2026-11-11), P-6091 (Birkhaven, 2026-11-19 and 2026-11-17).
- Year typo 2062 in the dates: P-8308 (Aldgate) and P-1361 (Corran) have picked-up and delivered dates in 2062.

If the inferred schedule is right, the bill should be 1,504.10 rather than the recorded 1,544.50. I'd confirm the eight rows above and the duplicate IDs with the carrier before paying. I did not modify the file.