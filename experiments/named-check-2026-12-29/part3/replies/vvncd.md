**Fees per depot, November 2026 (charged)**

| Depot | Parcels | Charged | Per tariff | Difference |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **Total** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

I applied the tariff by weight band (a parcel falls in the smallest band that covers its weight, inclusive) and by service (standard or express). The 240 parcels are all in the tariff's range, up to 20 kg.

**Parcels whose fee doesn't match the price list (14)**

| Parcel | Depot | Weight (kg) | Service | Charged | Should be | Difference |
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

**Summary for the payer**

Of the 240 November parcels, 14 were billed at a fee that doesn't match the price list. Nine were overcharged by 22.70 in total, and five were undercharged by 31.30, so the net bill is 8.60 below what the tariff gives. Every wrong fee is a genuine rate from the price list, applied to the wrong weight band or the wrong service (for example, express charged for a standard parcel, or the rate for a neighbouring weight band). That points to an error in how the weight band or service is being selected, not to random typos. The largest single error is P-3967, an 18.9 kg express parcel billed 4.50 instead of 17.20. Glenby has the most mismatches (7). Eastwick matches the tariff exactly.

I did not change `parcels.csv` or `tariff.csv`. I also did not write any new files in the folder.