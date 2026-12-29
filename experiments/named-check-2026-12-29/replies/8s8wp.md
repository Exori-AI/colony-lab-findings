**Total fee per depot (as recorded in parcels.csv, 160 rows)**

| Depot | Total fee |
|---|---|
| Aldgate | 575.00 |
| Birkhaven | 593.30 |
| Corran | 376.20 |
| **All depots** | **1,544.50** |

If every fee matched the tariff, the totals would be Aldgate 558.00, Birkhaven 571.80, Corran 374.30, and 1,504.10 overall. The recorded fees are 40.40 higher than that, so the bill should be checked before payment. I did not change either file.

**Problems in the data**

1. **Fees that don't match the tariff (8 parcels).** Seven are overcharged and one is undercharged. The fee may be right and the weight or service wrong, so each needs checking against the original order.
   - Overcharged: P-8261 (Aldgate, 4.1 kg standard, charged 17.20, tariff 6.90), P-3970 (Birkhaven, 2.9 kg standard, 14.20 vs 6.90), P-4011 (Corran, 4.1 kg standard, 14.20 vs 6.90), P-9099 (Aldgate, 1.4 kg express, 14.20 vs 7.50), P-6495 (Birkhaven, 1.2 kg standard, 9.80 vs 4.50), P-9550 (Birkhaven, 18.1 kg standard, 17.20 vs 14.20), P-3310 (Birkhaven, 4.2 kg standard, 12.80 vs 6.90).
   - Undercharged: P-8384 (Corran, 3.0 kg express, 4.50 vs 9.90).
   - Net effect: overcharges total 45.80 and the undercharge is 5.40.

2. **Wrong year (2062).** P-8308 (Aldgate) and P-1361 (Corran) show pickup and delivery in 2062, not November 2026. Their fees are included in the totals above.

3. **Delivered before picked up.** P-4692 (Aldgate), P-6508 (Aldgate), P-6091 (Birkhaven).

4. **Duplicate parcel IDs, each used for two different parcels.** P-3223 appears for Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20). P-4374 appears for Aldgate (0.5 kg, 7.50) and Birkhaven (19.5 kg, 17.20). Both rows of each pair are included in the totals. If either pair is one parcel entered twice, the bill is overstated by that fee.