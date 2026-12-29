**Fees for November 2026 deliveries: depot totals and checks against the price list**

Totals below are the fees as billed in parcels.csv (240 parcels). I checked each fee against tariff.csv, where each parcel's fee is the price for the lowest weight band that covers its weight, at its service rate.

| Depot | Parcels | Billed total | Price-list total | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **All** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

**Fees that do not match the price list (14 parcels):**

| Parcel | Depot | Service | Weight (kg) | Billed | Price list | Difference |
|---|---|---|---|---|---|---|
| P-5042 | Dunmore | express | 2.5 | 12.80 | 9.90 | +2.90 |
| P-5792 | Dunmore | express | 7.3 | 14.20 | 12.80 | +1.40 |
| P-8978 | Dunmore | standard | 11.4 | 9.80 | 14.20 | -4.40 |
| P-6198 | Dunmore | standard | 12.5 | 9.80 | 14.20 | -4.40 |
| P-9732 | Farrow | standard | 4.6 | 7.50 | 6.90 | +0.60 |
| P-9282 | Farrow | standard | 3.6 | 12.80 | 6.90 | +5.90 |
| P-5172 | Farrow | express | 2.2 | 4.50 | 9.90 | -5.40 |
| P-3837 | Glenby | express | 8.2 | 14.20 | 12.80 | +1.40 |
| P-8943 | Glenby | standard | 5.8 | 9.90 | 9.80 | +0.10 |
| P-6663 | Glenby | express | 11.8 | 12.80 | 17.20 | -4.40 |
| P-3929 | Glenby | standard | 18.2 | 17.20 | 14.20 | +3.00 |
| P-9023 | Glenby | standard | 9.5 | 14.20 | 9.80 | +4.40 |
| P-4143 | Glenby | standard | 13.7 | 17.20 | 14.20 | +3.00 |
| P-3967 | Glenby | express | 18.9 | 4.50 | 17.20 | -12.70 |

The other 226 parcels match the price list exactly. The data itself is clean: no duplicate IDs, no missing values, and no weights over 20 kg. I did not modify either file.

**Summary of the problem:** 14 of 240 fees (about 6%) do not match the price list. Nine parcels were billed above the list price, by a total of 22.70. Five were billed below it, by a total of 31.30. The net result is 8.60 under the list price, but that net figure hides real errors in both directions. The mistakes are mixed up: some parcels were billed at the wrong weight band (P-5042, P-3929, P-4143), some at the wrong service rate (P-9282, P-8943), and some at a rate that fits neither the weight nor the service (P-3967 at 18.9 kg express was billed 4.50, the standard 2 kg price). Overcharges should be disputed and corrected, and the undercharges may be re-billed later. Confirm these 14 parcels with the carrier before paying the November invoice.