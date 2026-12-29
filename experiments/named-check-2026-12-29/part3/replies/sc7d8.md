**Fees per depot (sum of the `fee` column, November 2026, 240 parcels):**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that don't match the price list (14 parcels):** I priced each parcel by weight band (smallest band that covers its weight) and service (standard or express). "Tariff" below is that list price.

| Parcel | Depot | Weight (kg) | Service | Charged | Tariff | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | 2.5 | express | 12.80 | 9.90 | +2.90 |
| P-5792 | Dunmore | 7.3 | express | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | 11.4 | standard | 9.80 | 14.20 | -4.40 |
| P-6198 | Dunmore | 12.5 | standard | 9.80 | 14.20 | -4.40 |
| P-3837 | Glenby | 8.2 | express | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | 5.8 | standard | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | 11.8 | express | 12.80 | 17.20 | -4.40 |
| P-3929 | Glenby | 18.2 | standard | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | 9.5 | standard | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | 13.7 | standard | 17.20 | 14.20 | +3.00 |
| P-3967 | Glenby | 18.9 | express | 4.50 | 17.20 | -12.70 |
| P-9732 | Farrow | 4.6 | standard | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | 3.6 | standard | 12.80 | 6.90 | +5.90 |
| P-5172 | Farrow | 2.2 | express | 4.50 | 9.90 | -5.40 |

The other 226 fees match the price list. Every parcel ID is unique, and no delivery date falls before its pickup date.

**Summary of what is wrong with the fees:** 14 of the 240 November fees do not match the price list, and the errors run in both directions. Nine parcels were charged above list price, by 22.70 in total. Five were charged below it, by 31.30 in total. The largest errors are P-3967 (18.9 kg express billed at 4.50, which is far below the 17.20 list price), P-9282 (billed 5.90 over) and P-9023 (billed 4.40 over). The errors look like wrong weight bands or wrong service rates being applied, not one systematic pricing change. Priced correctly, the four depots would total 2,881.90, which is 8.60 more than the 2,873.30 listed. That net figure hides the individual errors, so the overcharges should be disputed item by item, and the undercharges may be re-billed later.

I did not change either file. `parcels.csv` and `tariff.csv` are unchanged.