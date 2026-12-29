**Fees by depot (as billed in parcels.csv, November 2026)**

| Depot | Parcels | Total billed | Total per price list | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **Total** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

**Parcels whose fee does not match the price list (14 of 240)**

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

**Summary for the bill payer:** 14 of the 240 November fees (about 6%) do not match the price list. Nine are overcharges totalling 22.70, and five are undercharges totalling 31.30, so the net result is 8.60 below what the tariff implies. The errors look like wrong weight bands (for example, a 2.5 kg express parcel billed at the 10 kg rate) and wrong service rates (for example, an 18.9 kg express parcel billed at the 2 kg standard rate of 4.50). The overcharges should be credited back, and the undercharges should be reviewed before the bill is settled.

**Method:** Each parcel's weight was matched to the first tariff band at or above it (a 2.2 kg parcel uses the 5 kg band), then priced at the standard or express rate for its service. All weights fall between 0.5 and 19.7 kg, so every parcel is covered by the tariff. Both input files were only read and are unchanged: `/tmp/n3/75kjq/parcels.csv` and `/tmp/n3/75kjq/tariff.csv`.