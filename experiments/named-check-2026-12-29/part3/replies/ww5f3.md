**Fee check for November 2026 deliveries**

We have 240 parcels from four depots, all picked up and delivered in November 2026. Each fee was checked against the price list using the weight band (the lowest band whose limit is at or above the parcel's weight) and the service (standard or express) on that parcel's row.

**Total fee per depot (as charged)**

| Depot | Parcels | Total fee | Price-list total | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **All depots** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

**Parcels whose fee does not match the price list (14 of 240)**

| Parcel | Depot | Service | Weight (kg) | Charged | Price list |
|---|---|---|---|---|---|
| P-3837 | Glenby | express | 8.2 | 14.20 | 12.80 |
| P-3929 | Glenby | standard | 18.2 | 17.20 | 14.20 |
| P-3967 | Glenby | express | 18.9 | 4.50 | 17.20 |
| P-4143 | Glenby | standard | 13.7 | 17.20 | 14.20 |
| P-5042 | Dunmore | express | 2.5 | 12.80 | 9.90 |
| P-5172 | Farrow | express | 2.2 | 4.50 | 9.90 |
| P-5792 | Dunmore | express | 7.3 | 14.20 | 12.80 |
| P-6198 | Dunmore | standard | 12.5 | 9.80 | 14.20 |
| P-6663 | Glenby | express | 11.8 | 12.80 | 17.20 |
| P-8943 | Glenby | standard | 5.8 | 9.90 | 9.80 |
| P-8978 | Dunmore | standard | 11.4 | 9.80 | 14.20 |
| P-9023 | Glenby | standard | 9.5 | 14.20 | 9.80 |
| P-9282 | Farrow | standard | 3.6 | 12.80 | 6.90 |
| P-9732 | Farrow | standard | 4.6 | 7.50 | 6.90 |

**Summary of what is wrong with the fees**

Fourteen of the 240 parcels (about 6%) are billed at a fee that does not match the price list for their weight and service. Nine are overcharged, by 22.70 in total. Five are undercharged, by 31.30 in total. The net result is that the bill is 8.60 below the price list (2,873.30 charged against 2,881.90 expected). The errors look like wrong weight bands or the wrong service rate applied to a parcel, rather than one systematic rate change. The largest single errors are P-3967 (charged 4.50, expected 17.20) and P-9282 (charged 12.80, expected 6.90). Glenby accounts for 7 of the 14 mismatches. Eastwick's 60 fees all match the price list.

---

Notes on the method: I ran a Python script inline that printed every count and sum above (240 rows, 14 mismatches, 9 over, 5 under, 22.70 and 31.30 totals, and the depot totals). It also confirmed there were no duplicate parcel IDs and no dates outside November. I did not create or modify any file in `/tmp/n3/ww5f3`. The two input files are unchanged.