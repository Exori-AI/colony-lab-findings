**Fee totals per depot (November 2026, as recorded, all 160 rows):**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

These totals include the questionable rows below, unchanged. I did not modify the file.

**Things that look wrong**

1. **Duplicate parcel IDs with different contents:**
   - **P-3223** appears twice: Birkhaven (8.8 kg, fee 9.80) and Aldgate (11.2 kg, fee 14.20).
   - **P-4374** appears twice: Aldgate (0.5 kg, express, fee 7.50) and Birkhaven (19.5 kg, express, fee 17.20).

2. **Impossible dates (delivered before picked up):**
   - **P-4692** (Aldgate): picked up 2026-11-07, delivered 2026-11-04.
   - **P-6508** (Aldgate): picked up 2026-11-16, delivered 2026-11-11.
   - **P-6091** (Birkhaven): picked up 2026-11-19, delivered 2026-11-17.

3. **Wrong years (2062):**
   - **P-8308** (Aldgate): 2062-11-11 to 2062-11-12.
   - **P-1361** (Corran): 2062-11-25 to 2062-11-27.

4. **Fees that don't match the pattern the other rows follow.** Almost every row fits a consistent rate card by service and weight. These eight don't:
   - **P-8261** (Aldgate, standard, 4.1 kg): 17.20; other 2–5 kg standard parcels are 6.90.
   - **P-3970** (Birkhaven, standard, 2.9 kg): 14.20; expected 6.90.
   - **P-4011** (Corran, standard, 4.1 kg): 14.20; expected 6.90.
   - **P-3310** (Birkhaven, standard, 4.2 kg): 12.80; expected 6.90.
   - **P-9550** (Birkhaven, standard, 18.1 kg): 17.20; expected 14.20.
   - **P-6495** (Birkhaven, standard, 1.2 kg): 9.80; expected 4.50.
   - **P-9099** (Aldgate, express, 1.4 kg): 14.20; expected 7.50.
   - **P-8384** (Corran, express, 3.0 kg): 4.50; expected 9.90.

   If the pattern is right, the overcharges in these rows total about 17.00 at Aldgate, 21.50 at Birkhaven and 7.30 at Corran, partly offset by one undercharge of 5.40 at Corran. The rate card is inferred from the file, not from a published price list, so check it before disputing anything.

I did not flag the express 5–10 kg fee of 12.80 (P-4787, P-5937) because it appears only twice and may be a legitimate rate.