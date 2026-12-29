**Fee totals per depot (as recorded in parcels.csv, all 160 rows)**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

These are the sums of the fee column as it stands. Several rows look wrong (below), so the bill may need correcting.

**The price list is inferred, not given.** The data shows a consistent weight-band pattern, which I used to check the fees:

- Standard: up to 2 kg 4.50; 2–5 kg 6.90; 5–10 kg 9.80; over 10 kg 14.20
- Express: up to 2 kg 7.50; 2–5 kg 9.90; 5–10 kg 12.80; over 10 kg 17.20

The band edges at 2, 5 and 10 kg are my reading of the gaps in the weights, not confirmed rates. Express is consistently 3.00 above standard in each band.

**Parcels that need checking**

1. **Fee does not match the weight and service band** (8 parcels). Recorded fee, then the fee the pattern implies:
   - P-8261 (Aldgate, standard, 4.1 kg): 17.20 vs 6.90
   - P-3970 (Birkhaven, standard, 2.9 kg): 14.20 vs 6.90
   - P-4011 (Corran, standard, 4.1 kg): 14.20 vs 6.90
   - P-9099 (Aldgate, express, 1.4 kg): 14.20 vs 7.50
   - P-6495 (Birkhaven, standard, 1.2 kg): 9.80 vs 4.50
   - P-9550 (Birkhaven, standard, 18.1 kg): 17.20 vs 14.20
   - P-3310 (Birkhaven, standard, 4.2 kg): 12.80 vs 6.90
   - P-8384 (Corran, express, 3.0 kg): 4.50 vs 9.90

   If all eight were billed at the implied fee, the total would be 1,504.10 (Aldgate 558.00, Birkhaven 571.80, Corran 374.30).

2. **Same parcel ID, two different depots** (both rows are in the totals above, and I cannot tell which is real):
   - P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20)
   - P-4374: Aldgate (0.5 kg, express, 7.50) and Birkhaven (19.5 kg, express, 17.20)

3. **Delivered before it was picked up:**
   - P-4692 (picked up 2026-11-07, delivered 2026-11-04)
   - P-6508 (picked up 2026-11-16, delivered 2026-11-11)
   - P-6091 (picked up 2026-11-19, delivered 2026-11-17)

4. **Dates in 2062** (probably typos for 2026, since the rest of the file is November 2026):
   - P-8308 (Aldgate): picked up 2062-11-11, delivered 2062-11-12
   - P-1361 (Corran): picked up 2062-11-25, delivered 2062-11-27

I did not change the file. Its MD5 is unchanged.