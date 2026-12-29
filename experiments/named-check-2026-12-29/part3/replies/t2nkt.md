The total billed for November 2026 is 2,873.30 across 240 parcels, but 14 individual fees don't match the price list.

**Fee total per depot**

| Depot | Parcels | Fees billed |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees checked against the price list**

- 226 of 240 parcels match the price list for their weight band and service.
- 14 do not match. Five were undercharged (31.30 in total) and nine were overcharged (22.70 in total).
- The net effect is 8.60 less than the price list would give (2,873.30 billed against 2,881.90 expected).

| Parcel | Depot | Service | Weight (kg) | Billed | Price list | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | express | 2.5 | 12.80 | 9.90 | +2.90 |
| P-3837 | Glenby | express | 8.2 | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | standard | 5.8 | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | express | 11.8 | 12.80 | 17.20 | -4.40 |
| P-9732 | Farrow | standard | 4.6 | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | standard | 3.6 | 12.80 | 6.90 | +5.90 |
| P-5792 | Dunmore | express | 7.3 | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | standard | 11.4 | 9.80 | 14.20 | -4.40 |
| P-3929 | Glenby | standard | 18.2 | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | standard | 9.5 | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | standard | 13.7 | 17.20 | 14.20 | +3.00 |
| P-6198 | Dunmore | standard | 12.5 | 9.80 | 14.20 | -4.40 |
| P-3967 | Glenby | express | 18.9 | 4.50 | 17.20 | -12.70 |
| P-5172 | Farrow | express | 2.2 | 4.50 | 9.90 | -5.40 |

By depot, Glenby has 7 mismatches, Dunmore 4 and Farrow 3. Eastwick has none.

**Summary**

Of the 240 parcels in November 2026, 226 are billed correctly, but 14 fees do not match the price list. Nine parcels were overcharged by 22.70 in total and five were undercharged by 31.30 in total. The net result is 8.60 less than the price list gives, which hides both errors. Glenby accounts for half of the mismatches. The overcharges should be credited. The undercharges should be confirmed with the carrier before the bill is treated as settled, because they could be raised later as a claim.

The checks found no duplicate parcel IDs, no blank fields and no parcels heavier than the top band (20 kg). I did not change either file. The checks ran as an inline Python script that only read `/tmp/n3/t2nkt/parcels.csv` and `/tmp/n3/t2nkt/tariff.csv`, and it printed every count and sum used above.