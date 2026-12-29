**November 2026 fee totals by depot**

The fee column as recorded and the amounts recomputed from tariff.csv (weight band and service) differ. Eight rows are priced wrongly, and the totals below include them as recorded.

| Depot | Parcels | Total as recorded | Total at tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | 17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | 21.50 |
| Corran | 40 | 376.20 | 374.30 | 1.90 |
| **All depots** | **160** | **1,544.50** | **1,504.10** | **40.40** |

Currency is not stated in the files. I would not pay the recorded total until the rows below are confirmed. If the tariff is right, the amount due is 1,504.10.

**Fees that do not match the tariff**

| Parcel | Depot | Weight kg | Service | Recorded | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 | standard | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | 1.4 | express | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | 2.9 | standard | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | 1.2 | standard | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | 18.1 | standard | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | 4.2 | standard | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | 4.1 | standard | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | 3.0 | express | 4.50 | 9.90 | -5.40 |

Seven rows are overcharged by 45.80 in total. P-8384 is undercharged by 5.40, so the carrier could still bill that one. Most of the overcharges look like the fee from a neighbouring weight band or the other service.

**Other problems in the data**

- **Duplicate parcel IDs:**
  - P-3223 appears twice: Birkhaven (8.8 kg) and Aldgate (11.2 kg).
  - P-4374 appears twice: Aldgate (0.5 kg) and Birkhaven (19.5 kg).
  - Both rows of each pair are in the totals above, 48.70 in all. If these are double entries, one row of each pair should be removed.
- **Delivered before picked up:** P-4692 (picked up 2026-11-07, delivered 2026-11-04), P-6508 (2026-11-16 and 2026-11-11), P-6091 (2026-11-19 and 2026-11-17). Their fees match the tariff.
- **Year 2062 instead of 2026:** P-8308 (Aldgate) and P-1361 (Corran). Both are probably typos. Their fees match the tariff.

No parcel weighs more than 20 kg, so every parcel can be priced from the tariff. I did not change either file.