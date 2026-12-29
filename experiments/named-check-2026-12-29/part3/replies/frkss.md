The total fees per depot come to 2,873.30 across 240 parcels, and 14 parcels are billed at a fee that doesn't match the price list. A script (`/tmp/n3/frkss/check_fees.py`) printed every count and sum below. Neither CSV was changed.

**Total recorded fee per depot**

| Depot | Parcels | Recorded total | Price-list total | Recorded minus list |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 |
| **All** | **240** | **2,873.30** | **2,881.90** | **-8.60** |

**Parcels whose fee doesn't match the price list (14 of 240)**

Each fee was checked against the weight band (the smallest "up to" limit that covers the weight) and the service type.

| Parcel | Depot | Weight kg | Service | Recorded | Price list |
|---|---|---|---|---|---|
| P-5042 | Dunmore | 2.5 | express | 12.80 | 9.90 |
| P-3837 | Glenby | 8.2 | express | 14.20 | 12.80 |
| P-8943 | Glenby | 5.8 | standard | 9.90 | 9.80 |
| P-6663 | Glenby | 11.8 | express | 12.80 | 17.20 |
| P-9732 | Farrow | 4.6 | standard | 7.50 | 6.90 |
| P-9282 | Farrow | 3.6 | standard | 12.80 | 6.90 |
| P-5792 | Dunmore | 7.3 | express | 14.20 | 12.80 |
| P-8978 | Dunmore | 11.4 | standard | 9.80 | 14.20 |
| P-3929 | Glenby | 18.2 | standard | 17.20 | 14.20 |
| P-9023 | Glenby | 9.5 | standard | 14.20 | 9.80 |
| P-4143 | Glenby | 13.7 | standard | 17.20 | 14.20 |
| P-6198 | Dunmore | 12.5 | standard | 9.80 | 14.20 |
| P-3967 | Glenby | 18.9 | express | 4.50 | 17.20 |
| P-5172 | Farrow | 2.2 | express | 4.50 | 9.90 |

**Summary of the fee problems**

Fourteen of 240 parcels (5.8%) are billed at a fee that differs from the price list, and the errors run both ways. Nine parcels are overcharged by a total of 22.70, led by P-9282 (+5.90) and P-9023 (+4.40). Five parcels are undercharged by a total of 31.30, led by P-3967 (-12.70) and P-5172 (-5.40). The net result is 8.60 below the list price. Glenby has the most mismatches (7). The data itself is clean: no duplicate IDs, no blank fields, no deliveries before pickup, and no parcel over the 20 kg top band.