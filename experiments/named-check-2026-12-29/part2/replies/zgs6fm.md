**Depot totals (November 2026, 160 parcels)**

| Depot | Parcels | Total as recorded | Total at tariff rates | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **All depots** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

The "as recorded" column is the sum of the `fee` column. The tariff column recalculates each parcel from its weight and service in tariff.csv. Weight bands are inclusive of their upper limit (2.0 kg falls in the first band), and no parcel exceeds 20 kg.

**Problems in the data (15 parcel IDs, 17 rows)**

1. **Fee does not match the tariff (8 parcels).** Net overcharge is 45.80, offset by one undercharge of 5.40.
   - Overcharged: P-8261 (Aldgate, 17.20 charged vs 6.90), P-9099 (Aldgate, 14.20 vs 7.50), P-3970 (Birkhaven, 14.20 vs 6.90), P-6495 (Birkhaven, 9.80 vs 4.50), P-9550 (Birkhaven, 17.20 vs 14.20), P-3310 (Birkhaven, 12.80 vs 6.90), P-4011 (Corran, 14.20 vs 6.90).
   - Undercharged: P-8384 (Corran, 4.50 charged vs 9.90 for an express 3.0 kg parcel).
2. **Duplicate parcel IDs, with different depots and weights.** Each row is counted in the totals above, so it's unclear which is real.
   - P-3223: Birkhaven (8.8 kg, 9.80) and Aldgate (11.2 kg, 14.20).
   - P-4374: Aldgate (0.5 kg, express, 7.50) and Birkhaven (19.5 kg, express, 17.20).
3. **Delivered before picked up.** P-4692 (picked 11-07, delivered 11-04), P-6508 (picked 11-16, delivered 11-11), P-6091 (picked 11-19, delivered 11-17).
4. **Wrong year (2062).** P-8308 (Aldgate) and P-1361 (Corran) show 2062 dates. These are probably typos for 2026, but the dates need correcting.

I did not modify either file.