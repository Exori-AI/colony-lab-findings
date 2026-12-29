**Total fee per depot (November 2026, as recorded in parcels.csv)**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

These totals use the fee column exactly as recorded. Several fees don't match tariff.csv, so the amount you should pay may be different.

**Fees that don't match the tariff**

Fees are checked by service (standard or express) and weight band (up to 2, 5, 10 or 20 kg).

- Aldgate
  - P-8261: standard, 4.1 kg, charged 17.20, tariff 6.90 (overcharged 10.30)
  - P-9099: express, 1.4 kg, charged 14.20, tariff 7.50 (overcharged 6.70)
- Birkhaven
  - P-3970: standard, 2.9 kg, charged 14.20, tariff 6.90 (overcharged 7.30)
  - P-6495: standard, 1.2 kg, charged 9.80, tariff 4.50 (overcharged 5.30)
  - P-9550: standard, 18.1 kg, charged 17.20, tariff 14.20 (overcharged 3.00)
  - P-3310: standard, 4.2 kg, charged 12.80, tariff 6.90 (overcharged 5.90)
- Corran
  - P-4011: standard, 4.1 kg, charged 14.20, tariff 6.90 (overcharged 7.30)
  - P-8384: express, 3.0 kg, charged 4.50, tariff 9.90 (undercharged 5.40)

Tariff-based totals are Aldgate 558.00, Birkhaven 571.80 and Corran 374.30, or 1,504.10 overall. The recorded totals are higher by 17.00, 21.50 and 1.90.

**Other data problems**

- **Duplicate parcel IDs with different details:**
  - P-3223 appears twice: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
  - P-4374 appears twice: Aldgate (0.5 kg, 7.50) and Birkhaven (19.5 kg, 17.20).
  - Both pairs are counted in the totals above. If only one of each pair is real, the totals are overstated.
- **Delivered before pickup:** P-4692 (Aldgate), P-6508 (Aldgate), P-6091 (Birkhaven).
- **Dates in 2062 instead of 2026:** P-8308 (Aldgate) and P-1361 (Corran). Their fees match the tariff, but the dates are clearly wrong.

Nothing exceeds the 20 kg tariff limit, and every parcel was picked up in November. I did not change either file.