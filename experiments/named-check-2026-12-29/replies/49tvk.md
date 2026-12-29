**Total fee per depot (as recorded in parcels.csv, 160 deliveries):**

| Depot | Parcels | Total fee | Fee at tariff | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **Total** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

**Fees that do not match the price list: 8 parcels.** The price list was applied by weight band (up to 2, 5, 10, and 20 kg) and by service type.

| Parcel | Depot | Service | Weight (kg) | Charged | Should be | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | standard | 4.1 | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | express | 1.4 | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | standard | 2.9 | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | standard | 1.2 | 9.80 | 4.50 | +5.30 |
| P-3310 | Birkhaven | standard | 4.2 | 12.80 | 6.90 | +5.90 |
| P-9550 | Birkhaven | standard | 18.1 | 17.20 | 14.20 | +3.00 |
| P-4011 | Corran | standard | 4.1 | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | express | 3.0 | 4.50 | 9.90 | -5.40 |

Seven of these are overcharges totalling 45.80. One is an undercharge of 5.40 (P-8384). The net difference is 40.40, which matches the table above. The other 152 fees match the price list.

**Data problems to check before paying (these do not change the fee figures above):**
- P-8308 (Aldgate) and P-1361 (Corran) have pickup and delivery dates in 2062. This looks like a typo for 2026. I included both in the totals.
- P-4692, P-6508 and P-6091 show delivery dates before their pickup dates.
- Parcel IDs P-3223 and P-4374 each appear twice, once at Aldgate and once at Birkhaven. Both rows for each ID have correct fees, but the ID alone does not identify a delivery.

I did not modify either file.