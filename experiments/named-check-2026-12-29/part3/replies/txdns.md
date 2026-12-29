The per-depot totals are below, and 14 of the 240 fees do not match the price list. The two input files were not changed.

**Total fee per depot (November 2026)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that do not match the price list**

The price list sets fees by weight band (up to 2, 5, 10 and 20 kg) and by service (standard or express). I checked each parcel's fee against the band for its weight and service. Each parcel is named below with the fee charged, the fee the price list gives, and the difference.

| Parcel | Depot | Service | Weight (kg) | Charged | Should be | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | express | 2.5 | 12.80 | 9.90 | +2.90 |
| P-5792 | Dunmore | express | 7.3 | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | standard | 11.4 | 9.80 | 14.20 | -4.40 |
| P-6198 | Dunmore | standard | 12.5 | 9.80 | 14.20 | -4.40 |
| P-3837 | Glenby | express | 8.2 | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | standard | 5.8 | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | express | 11.8 | 12.80 | 17.20 | -4.40 |
| P-3929 | Glenby | standard | 18.2 | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | standard | 9.5 | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | standard | 13.7 | 17.20 | 14.20 | +3.00 |
| P-3967 | Glenby | express | 18.9 | 4.50 | 17.20 | -12.70 |
| P-9732 | Farrow | standard | 4.6 | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | standard | 3.6 | 12.80 | 6.90 | +5.90 |
| P-5172 | Farrow | express | 2.2 | 4.50 | 9.90 | -5.40 |

By depot, Glenby has 7 mismatches, Dunmore 4, Farrow 3 and Eastwick none.

**Summary of the fee problems**

- 14 of 240 fees (about 6%) are wrong. The charged total for these parcels is 161.40, against 170.00 under the price list.
- 9 parcels were overcharged, by 22.70 in total.
- 5 parcels were undercharged, by 31.30 in total.
- Overall, the wrong fees under-bill by 8.60.
- Every wrong fee is a valid price from the list, but it belongs to a different weight band or service than the parcel's own. The likely cause is a band or service lookup error, not made-up amounts.
- Other checks passed: there are no duplicate or blank rows, all dates are in November 2026, delivery never comes before pickup, and all weights are within the 20 kg limit of the price list.

**Assumptions and how the figures were produced**

- Band limits are treated as inclusive. Two parcels weighing exactly 10.0 kg (P-1423 and P-2085) were charged the 10 kg rate and match under this reading.
- Two Python scripts computed all counts and sums above, and I ran them against the files without saving anything into the folder.