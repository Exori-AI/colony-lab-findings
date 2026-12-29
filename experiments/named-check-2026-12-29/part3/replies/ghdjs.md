**Fees per depot (as charged)**

| Depot | Parcels | Total fee charged | Tariff total | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **Total** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

Each fee was checked against tariff.csv using the lowest weight band that covers the parcel's weight (bands are "up to" and inclusive), at the standard or express rate for that parcel. Difference = charged minus tariff.

**Parcels whose fee does not match the tariff (14 of 240)**

| Parcel | Depot | Service | Weight (kg) | Charged | Tariff | Difference |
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

Dunmore has 4 mismatches, Glenby 7, Farrow 3, and Eastwick none.

**Summary**

Of the 240 parcels, 14 were billed at a fee that does not match the price list. Nine were overcharged, by 22.70 in total, and five were undercharged, by 31.30 in total, so the net effect is 8.60 less than the tariff. Glenby accounts for half of the errors, and its total is 5.20 below the tariff. Several errors are large: P-9282 was charged 12.80 (the express rate) for a standard parcel, P-5172 was charged the standard rate of 4.50 for an express parcel, and P-3967 was charged 4.50 at 18.9 kg, where the tariff is 17.20. These look like wrong weight bands or wrong service rates, so the affected fees should be reviewed before the bill is paid.

I printed every count and sum above with a script, which I ran from stdin so nothing was written to /tmp/n3/ghdjs. Neither CSV was changed.