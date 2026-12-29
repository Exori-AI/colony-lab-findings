**Fee totals per depot (as recorded, 160 rows, November 2026)**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

**Problems in the data**

1. **Fees that don't match the weight and service pattern.** The file's own fees follow consistent bands: standard is 4.50 up to 2 kg, 6.90 up to 5 kg, 9.80 up to 10 kg, and 14.20 up to 20 kg. Express is 7.50 up to 2 kg, 9.90 up to 5 kg, 12.80 up to 10 kg, and 17.20 up to 20 kg. Eight parcels break these bands:
   - P-8261 (Aldgate): 4.1 kg standard charged 17.20, expected 6.90
   - P-3970 (Birkhaven): 2.9 kg standard charged 14.20, expected 6.90
   - P-4011 (Corran): 4.1 kg standard charged 14.20, expected 6.90
   - P-3310 (Birkhaven): 4.2 kg standard charged 12.80, expected 6.90
   - P-6495 (Birkhaven): 1.2 kg standard charged 9.80, expected 4.50
   - P-9550 (Birkhaven): 18.1 kg standard charged 17.20, expected 14.20
   - P-9099 (Aldgate): 1.4 kg express charged 14.20, expected 7.50
   - P-8384 (Corran): 3.0 kg express charged 4.50, expected 9.90 (undercharged)

   I inferred these bands from the file, since no rate card was provided. If the bands are right, the net overcharge is 40.40: Aldgate 17.00, Birkhaven 21.50, Corran 1.90. Corrected totals would be roughly Aldgate 558.00, Birkhaven 571.80, Corran 374.30 (1,504.10 overall).

2. **Same parcel ID at two depots.** P-3223 appears for Birkhaven (9.80) and Aldgate (14.20). P-4374 appears for Aldgate (7.50) and Birkhaven (17.20). Each pair has different weights, so at least one row in each pair is probably wrong. I can't tell which from the file.

3. **Delivered before picked up.**
   - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
   - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
   - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

4. **Impossible years (2062).** P-8308 (Aldgate) and P-1361 (Corran) have pickup and delivery dates in 2062. These are probably typos for 2026.

The file was not modified. Total fees above are the figures as recorded, and the corrected figures are my estimate, so the bills should be checked against the carrier's rate card before paying.