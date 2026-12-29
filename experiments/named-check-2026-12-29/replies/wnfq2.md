**Fee per depot (November 2026, 160 parcels)**

| Depot | Parcels | Total as recorded | Total at tariff rates | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **All depots** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The tariff figures price each parcel by service and weight band from tariff.csv. Every weight is within the top band (max 19.7 kg), and I assumed the same tariff applies at all depots.

**Problems in the data**

1. **Fee does not match the tariff.** Seven parcels were charged more than the tariff, and one was charged less:
   - P-8261 (Aldgate): 4.1 kg standard, charged 17.20, tariff 6.90
   - P-3970 (Birkhaven): 2.9 kg standard, charged 14.20, tariff 6.90
   - P-4011 (Corran): 4.1 kg standard, charged 14.20, tariff 6.90
   - P-9099 (Aldgate): 1.4 kg express, charged 14.20, tariff 7.50
   - P-6495 (Birkhaven): 1.2 kg standard, charged 9.80, tariff 4.50
   - P-9550 (Birkhaven): 18.1 kg standard, charged 17.20, tariff 14.20
   - P-3310 (Birkhaven): 4.2 kg standard, charged 12.80, tariff 6.90
   - P-8384 (Corran): 3.0 kg express, charged 4.50, tariff 9.90 (undercharged)

2. **Delivered before picked up:** P-4692 (picked up 2026-11-07, delivered 11-04), P-6508 (11-16 / 11-11), P-6091 (11-19 / 11-17).

3. **Year typed as 2062:** P-8308 (Aldgate) and P-1361 (Corran). These are probably 2026 typos. Their fees match the tariff.

4. **Duplicate parcel IDs, each used at two depots:**
   - P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20)
   - P-4374: Aldgate (0.5 kg express, 7.50) and Birkhaven (19.5 kg express, 17.20)

   Both pairs have different weights and depots, so they may be two parcels with a reused ID, or one parcel entered twice. The totals above include both rows. If one row in each pair is a duplicate, the recorded total drops by 9.80 + 14.20 or 7.50 + 17.20, depending on which is removed.

The per-depot differences come from items 1 and 4. Items 2 and 3 do not change the fee totals. Before paying, I would confirm the flagged fees and the duplicate IDs with whoever produced the file. The tariff-based total (1,504.10) is the figure to check the bill against, provided the tariff is correct.

I did not modify parcels.csv or tariff.csv.