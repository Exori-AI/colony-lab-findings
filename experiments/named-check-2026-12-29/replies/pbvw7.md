**Total fee per depot (as recorded in parcels.csv, 160 rows)**

| Depot | Parcels | Total |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All depots** | **160** | **1,544.50** |

**Fees that do not match the price list (8 parcels)**

Each fee should be the tariff price for the parcel's weight band (up to 2, 5, 10 or 20 kg) and service.

| Parcel | Depot | Weight | Service | Fee charged | Tariff price | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 kg | standard | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | 1.4 kg | express | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | 2.9 kg | standard | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | 1.2 kg | standard | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | 18.1 kg | standard | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | 4.2 kg | standard | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | 4.1 kg | standard | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | 3.0 kg | express | 4.50 | 9.90 | -5.40 |

Seven parcels were overcharged by 45.80 in total, and one was undercharged by 5.40. The net overcharge is 40.40. At tariff prices the totals would be Aldgate 558.00, Birkhaven 571.80, Corran 374.30, and 1,504.10 overall.

**Other problems in the data**

- **Duplicate parcel IDs:**
  - P-3223 appears twice: Birkhaven (8.8 kg) and Aldgate (11.2 kg).
  - P-4374 appears twice: Aldgate (0.5 kg) and Birkhaven (19.5 kg).
  - Either these are ID collisions or some parcels are billed twice. Both rows are included in the totals above.
- **Delivered before picked up:** P-4692 (picked up 2026-11-07, delivered 2026-11-04), P-6508 (picked up 11-16, delivered 11-11), and P-6091 (picked up 11-19, delivered 11-17).
- **Dates in 2062:** P-8308 (Aldgate) and P-1361 (Corran) show pickup and delivery in 2062. These are probably typos for 2026, and they are outside November. Their fees match the tariff.

I did not change either file.