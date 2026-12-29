The file is unchanged. Recorded fees total 1,544.50, but the fees imply a price list that would total 1,504.10, so the recorded amounts are 40.40 higher. I inferred the price list from the file itself, so check it against the actual tariff before disputing anything.

**Totals per depot** (currency is not stated in the file)

| Depot | Parcels | Recorded total | Total at price list | Difference |
|---|---|---|---|---|
| Aldgate | 63 | 575.00 | 558.00 | +17.00 |
| Birkhaven | 57 | 593.30 | 571.80 | +21.50 |
| Corran | 40 | 376.20 | 374.30 | +1.90 |
| **All** | **160** | **1,544.50** | **1,504.10** | **+40.40** |

**Inferred price list** (weight is the parcel's weight in kg)

| Weight | Standard | Express |
|---|---|---|
| up to 2.0 | 4.50 | 7.50 |
| 2.1 to 5.0 | 6.90 | 9.90 |
| 5.1 to 10.0 | 9.80 | 12.80 |
| 10.1 to 20.0 | 14.20 | 17.20 |

152 of the 160 rows match this table exactly. The eight that don't are:

| Parcel | Depot | Service | Weight | Recorded | Price list | Difference |
|---|---|---|---|---|---|---|
| P-8261 | Aldgate | standard | 4.1 | 17.20 | 6.90 | +10.30 |
| P-9099 | Aldgate | express | 1.4 | 14.20 | 7.50 | +6.70 |
| P-3970 | Birkhaven | standard | 2.9 | 14.20 | 6.90 | +7.30 |
| P-6495 | Birkhaven | standard | 1.2 | 9.80 | 4.50 | +5.30 |
| P-9550 | Birkhaven | standard | 18.1 | 17.20 | 14.20 | +3.00 |
| P-3310 | Birkhaven | standard | 4.2 | 12.80 | 6.90 | +5.90 |
| P-4011 | Corran | standard | 4.1 | 14.20 | 6.90 | +7.30 |
| P-8384 | Corran | express | 3.0 | 4.50 | 9.90 | -5.40 |

Seven of these are overcharges (45.80 in total) and one is an undercharge (5.40).

**Other problems in the data**

- **Delivered before picked up:** P-4692 (picked up 2026-11-07, delivered 2026-11-04), P-6508 (2026-11-16 and 2026-11-11), P-6091 (2026-11-19 and 2026-11-17).
- **Dates in 2062:** P-8308 (2062-11-11 and 2062-11-12) and P-1361 (2062-11-25 and 2062-11-27). Their fees match the price list, so these are likely typos in the dates.
- **Duplicate parcel IDs:** P-3223 appears twice (Birkhaven, 8.8 kg, 9.80; Aldgate, 11.2 kg, 14.20). P-4374 also appears twice (Aldgate, 0.5 kg, 7.50; Birkhaven, 19.5 kg, 17.20). Each row's fee matches its own weight, but the two rows per ID have different depots and weights. I included all four rows in the totals. Confirm whether these are separate parcels or the same parcel recorded twice.