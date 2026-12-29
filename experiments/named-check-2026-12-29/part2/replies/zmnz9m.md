Totals per depot, as recorded in the file (160 rows, 1,544.50 in all). The file was not changed.

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |

The data has several problems, and the totals above include all of them as recorded:

**Duplicate parcel IDs (two rows each, different depot, weight and fee):**
- P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20)
- P-4374: Aldgate (0.5 kg, express, 7.50) and Birkhaven (19.5 kg, express, 17.20)

**Impossible dates:**
- P-8308 (Aldgate) and P-1361 (Corran) are dated 2062. These are probably typos for 2026, and P-8308 and P-1361 may be the only rows that fall outside the period if the year is wrong.

**Delivered before picked up:**
- P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
- P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
- P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

**Fees that don't fit the pattern of the other rows:** I inferred the rate bands from the rest of the file, since I have no official rate card. Each of these differs from the band the other rows of the same service and weight follow:
- P-8261 (Aldgate): standard, 4.1 kg, charged 17.20, expected 6.90
- P-9099 (Aldgate): express, 1.4 kg, charged 14.20, expected 7.50
- P-3970 (Birkhaven): standard, 2.9 kg, charged 14.20, expected 6.90
- P-6495 (Birkhaven): standard, 1.2 kg, charged 9.80, expected 4.50
- P-9550 (Birkhaven): standard, 18.1 kg, charged 17.20, expected 14.20
- P-3310 (Birkhaven): standard, 4.2 kg, charged 12.80, expected 6.90
- P-4011 (Corran): standard, 4.1 kg, charged 14.20, expected 6.90
- P-8384 (Corran): express, 3.0 kg, charged 4.50, expected 9.90

If those expected fees are right, the recorded totals are overstated by about 17.00 at Aldgate (P-8261 and P-9099), about 21.50 at Birkhaven (P-3970, P-6495, P-9550, P-3310), and about 1.90 net at Corran (P-4011 overcharged, P-8384 undercharged). Please check these against the actual rate card before paying.