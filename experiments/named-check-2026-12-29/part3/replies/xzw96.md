**Fees per depot (as billed, November 2026)**

| Depot | Parcels | Total billed |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that don't match the price list (14 parcels)**

Each fee was checked against the weight band (the smallest band "up to kg" that covers the weight) and the service level in tariff.csv.

| Parcel | Depot | Weight kg | Service | Billed | Should be | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | 2.5 | express | 12.80 | 9.90 | +2.90 |
| P-5792 | Dunmore | 7.3 | express | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | 11.4 | standard | 9.80 | 14.20 | -4.40 |
| P-6198 | Dunmore | 12.5 | standard | 9.80 | 14.20 | -4.40 |
| P-9732 | Farrow | 4.6 | standard | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | 3.6 | standard | 12.80 | 6.90 | +5.90 |
| P-5172 | Farrow | 2.2 | express | 4.50 | 9.90 | -5.40 |
| P-3837 | Glenby | 8.2 | express | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | 5.8 | standard | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | 11.8 | express | 12.80 | 17.20 | -4.40 |
| P-3929 | Glenby | 18.2 | standard | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | 9.5 | standard | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | 13.7 | standard | 17.20 | 14.20 | +3.00 |
| P-3967 | Glenby | 18.9 | express | 4.50 | 17.20 | -12.70 |

The other 226 parcels match the price list. No parcel is over 20 kg, so none falls outside the tariff. There are no duplicate IDs and no missing or malformed values.

**Summary for the person paying the bill**

Of the 240 parcels, 14 are billed at the wrong amount. Nine are overcharged by a total of 22.70, and five are undercharged by a total of 31.30. The net effect is that the bill is 8.60 lower than the price list says it should be, so the correct total is 2,881.90, not 2,873.30. Most of the errors come from the wrong weight band or the wrong service rate being applied. Some errors are large, such as P-3967 at 4.50 instead of 17.20 and P-9282 at 12.80 instead of 6.90. The overcharges should be refunded or credited. The undercharges mean a correction could still be billed later, so the depot figures above should be treated as provisional until the 14 parcels are reviewed.

The two files in /tmp/n3/xzw96 (parcels.csv and tariff.csv) were not modified.