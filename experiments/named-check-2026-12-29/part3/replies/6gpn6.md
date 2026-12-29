All 240 November parcels were checked against tariff.csv. Both files are unchanged. The figures below come from one script run that printed every count and sum.

**Total recorded fee per depot**

| Depot | Parcels | Recorded fees | Price-list total | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **Total** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

**Fees that don't match the price list: 14 of 240 parcels**

| Parcel | Depot | Weight (kg) | Service | Recorded fee | Price-list fee | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | 2.5 | express | 12.80 | 9.90 | +2.90 |
| P-3837 | Glenby | 8.2 | express | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | 5.8 | standard | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | 11.8 | express | 12.80 | 17.20 | -4.40 |
| P-9732 | Farrow | 4.6 | standard | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | 3.6 | standard | 12.80 | 6.90 | +5.90 |
| P-5792 | Dunmore | 7.3 | express | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | 11.4 | standard | 9.80 | 14.20 | -4.40 |
| P-3929 | Glenby | 18.2 | standard | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | 9.5 | standard | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | 13.7 | standard | 17.20 | 14.20 | +3.00 |
| P-6198 | Dunmore | 12.5 | standard | 9.80 | 14.20 | -4.40 |
| P-3967 | Glenby | 18.9 | express | 4.50 | 17.20 | -12.70 |
| P-5172 | Farrow | 2.2 | express | 4.50 | 9.90 | -5.40 |

- 226 parcels match the price list exactly.
- 9 parcels were overcharged, by 22.70 in total.
- 5 parcels were undercharged, by 31.30 in total.
- The net difference is -8.60. Glenby has 7 of the 14 errors.

**Summary of the fee problem**

Fourteen of the 240 November fees (about 6%) don't match the price list, and they move in both directions: nine parcels were overcharged by 22.70 and five were undercharged by 31.30, leaving the bill 8.60 below the list total. Every wrong amount is a valid rate from the tariff table, so the errors look like lookups landing on the wrong weight band or the wrong service (standard or express), not random amounts. The largest single errors are P-9282 (+5.90, billed 12.80 where 6.90 applies) and P-3967 (-12.70, billed 4.50 where 17.20 applies). Each of the 14 should be corrected to its price-list fee before the bill is settled.

**Method:** A parcel's fee is the price for its service at the smallest band whose limit is at or above its weight, so a 10.0 kg parcel uses the 10 kg band. All weights are between 0.5 and 19.7 kg, so no parcel is above the top band. None of the 14 mismatched parcels sits exactly on a band limit, so this rule does not change any result.