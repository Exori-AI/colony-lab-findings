**Totals per depot (as billed, all 160 rows)**

| Depot | Total fee | At price list |
|---|---|---|
| Aldgate | 575.00 | 558.00 |
| Birkhaven | 593.30 | 571.80 |
| Corran | 376.20 | 374.30 |
| **Total** | **1,544.50** | **1,504.10** |

The billed total is 40.40 higher than the price list gives. Aldgate is over by 17.00, Birkhaven by 21.50, and Corran by 1.90.

**Fee check: 8 of 160 parcels do not match the price list**

| Parcel | Depot | Weight (kg) | Service | Billed | Should be | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | 4.1 | standard | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | 1.4 | express | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | 2.9 | standard | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | 1.2 | standard | 9.80 | 4.50 | +5.30 |
| P-3310 | Birkhaven | 4.2 | standard | 12.80 | 6.90 | +5.90 |
| P-9550 | Birkhaven | 18.1 | standard | 17.20 | 14.20 | +3.00 |
| P-4011 | Corran | 4.1 | standard | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | 3.0 | express | 4.50 | 9.90 | -5.40 |

Seven parcels are overcharged by 45.80 in total. One is undercharged by 5.40, which gives the net 40.40.

**Data problems to check before paying**

- **Duplicate parcel IDs.** P-3223 appears twice (Birkhaven 8.8 kg, Aldgate 11.2 kg). P-4374 also appears twice (Aldgate 0.5 kg, Birkhaven 19.5 kg). Each row's fee matches the price list, and all four rows are included in the totals. If any of these are the same parcel entered twice, the totals drop accordingly.
- **Wrong years.** P-8308 (Aldgate, 6.90) and P-1361 (Corran, 14.20) are dated 2062 instead of 2026. They are included in the totals. They look like typos, but they should be corrected in the source.
- **Delivered before pickup.** P-4692, P-6508 and P-6091 show a delivery date earlier than the pickup date. Their fees are correct, so they are included.
- **Weights.** The heaviest parcel is 19.7 kg, so every parcel falls within the price list. The tariff has no bands above 20 kg.

I did not change either file.