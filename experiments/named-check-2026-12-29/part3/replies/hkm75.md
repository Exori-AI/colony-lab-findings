**Fees per depot (as charged, November 2026)**

| Depot | Parcels | Charged | Tariff would give | Difference | Mismatched parcels |
|---|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | -4.50 | 4 |
| Eastwick | 60 | 731.60 | 731.60 | 0.00 | 0 |
| Farrow | 55 | 653.30 | 652.20 | +1.10 | 3 |
| Glenby | 72 | 865.00 | 870.20 | -5.20 | 7 |
| **All** | **240** | **2,873.30** | **2,881.90** | **-8.60** | **14** |

**Fees that don't match the price list (14 of 240 parcels; 226 match)**

| Parcel | Depot | Service | kg | Charged | Tariff | Difference |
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

Overcharged: 9 parcels, +22.70 in total. Undercharged: 5 parcels, -31.30 in total.

**Summary**

The November bill totals 2,873.30, which is 8.60 less than the price list gives (2,881.90). That net figure hides two problems. Nine parcels were charged 22.70 more than the tariff allows, and these are the amounts to dispute. Five parcels were charged 31.30 less, so the carrier may later try to recover that. Glenby has the most errors (7 parcels). Every wrong fee is a valid price from the tariff, but it is for a different weight band or service than the parcel's actual weight and service, so the lookups look like the error source rather than random amounts. Parcels are weighed from 0.5 to 19.7 kg, so none fall outside the top band.

**Assumptions and checks**
- A weight that equals a band limit is in that band. Two parcels weigh exactly 10.0 kg (P-1423 and P-2085) and match the tariff under this reading.
- The counts and sums above were printed by Python scripts run in this session. The scripts only read the files and did not write anything. The two files in /tmp/n3/hkm75 were not changed.