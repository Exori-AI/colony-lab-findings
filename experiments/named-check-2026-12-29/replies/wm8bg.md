Totals per depot, as billed, for the 160 parcels in November 2026:

| Depot | Parcels | Total billed |
|---|---|---|
| Aldgate | 63 | 575.00 |
| Birkhaven | 57 | 593.30 |
| Corran | 40 | 376.20 |
| **All** | **160** | **1,544.50** |

At the price list, the same parcels come to 1,504.10, so the bill is 40.40 too high overall.

**Fees that don't match the price list (8 parcels):**

| Parcel | Depot | Service | Weight (kg) | Billed | Should be | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | standard | 4.1 | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | express | 1.4 | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | standard | 2.9 | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | standard | 1.2 | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | standard | 18.1 | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | standard | 4.2 | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | standard | 4.1 | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | express | 3.0 | 4.50 | 9.90 | -5.40 |

Seven parcels are overcharged by 45.80 in total. P-8384 is undercharged by 5.40, which gives the net 40.40. Aldgate is over by 17.00, Birkhaven by 21.50, and Corran by 1.90.

**Other problems in parcels.csv (fees for these are correct; please check the records):**
- Two parcel IDs each appear twice, for different depots, weights and fees: P-3223 (Birkhaven 8.8 kg and Aldgate 11.2 kg) and P-4374 (Aldgate 0.5 kg and Birkhaven 19.5 kg). All four rows are included in the totals above. If any of them is a duplicate entry rather than a second parcel, the depot totals will change.
- P-8308 and P-1361 have pickup and delivery dates in 2062, which is probably a typo for 2026.
- P-4692, P-6508 and P-6091 show delivery dates before their pickup dates.

Both files were only read; nothing in /tmp/nc/wm8bg was changed.