**Totals per depot (November 2026, as recorded in parcels.csv)**

| Depot | Parcels | Total fee |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

**Fee check against tariff.csv:** 8 parcels do not match the price list. The tariff applies the weight band (up to 2, 5, 10 or 20 kg) and the service (standard or express).

| Parcel | Depot | Service | Weight (kg) | Charged | Tariff |
|---|---|---|---|---|---|
| P-8261 | Aldgate | standard | 4.1 | 17.20 | 6.90 |
| P-9099 | Aldgate | express | 1.4 | 14.20 | 7.50 |
| P-3970 | Birkhaven | standard | 2.9 | 14.20 | 6.90 |
| P-6495 | Birkhaven | standard | 1.2 | 9.80 | 4.50 |
| P-9550 | Birkhaven | standard | 18.1 | 17.20 | 14.20 |
| P-3310 | Birkhaven | standard | 4.2 | 12.80 | 6.90 |
| P-4011 | Corran | standard | 4.1 | 14.20 | 6.90 |
| P-8384 | Corran | express | 3.0 | 4.50 | 9.90 |

Seven of these were overcharged and one (P-8384) was undercharged. Net effect is 40.40 above the tariff.

**Other problems in the data (fees for these match the tariff):**
- **Duplicate parcel IDs:** P-3223 and P-4374 each appear twice with different depots, weights and fees. Both rows are included in the totals above. If one of each pair is a keying error, the depot totals will change.
- **Delivered before picked up:** P-4692 (Aldgate), P-6508 (Aldgate) and P-6091 (Birkhaven).
- **Delivery dates in 2062:** P-8308 (Aldgate) and P-1361 (Corran). These are probably typos for 2026.

I did not modify either file.