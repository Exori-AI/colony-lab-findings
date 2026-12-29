**Fees for November 2026 deliveries (240 parcels)**

Totals as billed, per depot:

| Depot | Parcels | Total fee (as billed) | Mismatched parcels | Billed minus tariff |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 4 | -4.50 |
| Eastwick | 60 | 731.60 | 0 | 0.00 |
| Farrow | 55 | 653.30 | 3 | +1.10 |
| Glenby | 72 | 865.00 | 7 | -5.20 |
| **Total** | **240** | **2,873.30** | **14** | **-8.60** |

Each fee was checked against tariff.csv, using the weight band (up to and including the band limit) and the service (standard or express). These 14 parcels don't match:

| Parcel | Depot | Weight (kg) | Service | Billed | Tariff |
|---|---|---|---|---|---|
| P-5042 | Dunmore | 2.5 | express | 12.80 | 9.90 |
| P-5792 | Dunmore | 7.3 | express | 14.20 | 12.80 |
| P-8978 | Dunmore | 11.4 | standard | 9.80 | 14.20 |
| P-6198 | Dunmore | 12.5 | standard | 9.80 | 14.20 |
| P-3837 | Glenby | 8.2 | express | 14.20 | 12.80 |
| P-8943 | Glenby | 5.8 | standard | 9.90 | 9.80 |
| P-6663 | Glenby | 11.8 | express | 12.80 | 17.20 |
| P-3929 | Glenby | 18.2 | standard | 17.20 | 14.20 |
| P-9023 | Glenby | 9.5 | standard | 14.20 | 9.80 |
| P-4143 | Glenby | 13.7 | standard | 17.20 | 14.20 |
| P-3967 | Glenby | 18.9 | express | 4.50 | 17.20 |
| P-9732 | Farrow | 4.6 | standard | 7.50 | 6.90 |
| P-9282 | Farrow | 3.6 | standard | 12.80 | 6.90 |
| P-5172 | Farrow | 2.2 | express | 4.50 | 9.90 |

**Summary for the payer:** 14 of 240 fees (about 6%) don't match the price list, and they go both ways. Nine parcels were overcharged by 22.70 in total; the largest are P-9282 (+5.90) and P-9023 (+4.40). Five parcels were undercharged by 31.30 in total, the largest being P-3967 (-12.70). The net effect is that the bill of 2,873.30 is 8.60 below what the tariff gives (2,881.90). The overcharges are the ones to dispute now. The undercharges are likely to come back as corrections, so the bill may not be final. Eastwick has no errors. The cause looks like fees being taken from the wrong weight band or service. P-3967 and P-5172 are the clearest cases, both billed at 4.50 when the tariff says 17.20 and 9.90.

I did not modify parcels.csv or tariff.csv.