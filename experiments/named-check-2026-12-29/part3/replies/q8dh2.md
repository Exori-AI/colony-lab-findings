**Total fee per depot (November 2026, 240 parcels)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that don't match the price list**

I priced each parcel by service and weight band from tariff.csv. Upper limits are inclusive, so 10.0 kg falls in the 10 kg band. All parcels weigh under 20 kg.

| Parcel | Depot | Service | Weight (kg) | Billed | Tariff | Difference |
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

The other 226 parcels match the price list.

**Summary of what's wrong with the fees**

14 of 240 parcels (about 6%) are billed at a fee that differs from the price list. Nine are overcharged by 22.70 in total, the largest being P-9282 at +5.90. Five are undercharged by 31.30 in total, the largest being P-3967 at -12.70, an 18.9 kg express parcel billed at the 2 kg standard rate. Several fees look like the wrong service or weight band was applied. The net effect is that the bill is 8.60 below what the price list gives (2,873.30 billed against 2,881.90 expected). The overcharges are what you should dispute. The undercharges may be corrected in a later bill.

I did not change parcels.csv or tariff.csv.