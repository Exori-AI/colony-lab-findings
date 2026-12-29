**Total fee per depot (as recorded in parcels.csv, all 160 rows):**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

**Problems in the data**

These totals include every row as recorded. Several rows look wrong, so the bill may need correcting.

1. **Fees that don't match the tariff.** Each fee was checked against the weight band and service level in tariff.csv. Eight parcels are off:
   - P-8261 (Aldgate): 4.1 kg standard, billed 17.20, tariff 6.90 (+10.30)
   - P-9099 (Aldgate): 1.4 kg express, billed 14.20, tariff 7.50 (+6.70)
   - P-3970 (Birkhaven): 2.9 kg standard, billed 14.20, tariff 6.90 (+7.30)
   - P-3310 (Birkhaven): 4.2 kg standard, billed 12.80, tariff 6.90 (+5.90)
   - P-6495 (Birkhaven): 1.2 kg standard, billed 9.80, tariff 4.50 (+5.30)
   - P-9550 (Birkhaven): 18.1 kg standard, billed 17.20, tariff 14.20 (+3.00)
   - P-4011 (Corran): 4.1 kg standard, billed 14.20, tariff 6.90 (+7.30)
   - P-8384 (Corran): 3.0 kg express, billed 4.50, tariff 9.90 (-5.40)

   At tariff rates the total would be 1,504.10, which is 40.40 less than billed. By depot, the difference is Aldgate +17.00, Birkhaven +21.50, Corran +1.90.

2. **Duplicate parcel IDs with different depots and weights.**
   - P-3223 appears twice: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
   - P-4374 appears twice: Aldgate (0.5 kg, 7.50) and Birkhaven (19.5 kg, 17.20).

   Both rows are included in the totals above.

3. **Delivered before picked up.**
   - P-4692 (Aldgate): picked up 2026-11-07, delivered 2026-11-04
   - P-6508 (Aldgate): picked up 2026-11-16, delivered 2026-11-11
   - P-6091 (Birkhaven): picked up 2026-11-19, delivered 2026-11-17

4. **Wrong year (2062).** P-8308 (Aldgate) and P-1361 (Corran) have dates in 2062 instead of 2026. Their fees match the tariff, so this is probably a typo.

I only read both files and did not change either one.