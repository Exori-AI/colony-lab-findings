Fee totals per depot, from the 240 parcels in `/tmp/n3/68ctc/parcels.csv`:

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All** | **240** | **2,873.30** |

**Fee check:** I priced each parcel by taking the smallest weight band in `tariff.csv` that covers its weight, then the standard or express column for its service. 14 parcels don't match the price list:

- **Dunmore:** P-5042, P-5792, P-8978, P-6198
- **Farrow:** P-9732, P-9282, P-5172
- **Glenby:** P-3837, P-8943, P-6663, P-3929, P-9023, P-4143, P-3967

Eastwick has no mismatches.

**Summary for the bill:** Nine parcels are overcharged by 22.70 in total. The largest is P-9282, a 3.6 kg standard parcel billed 12.80 instead of 6.90. Five parcels are undercharged by 31.30 in total. The largest is P-3967, an 18.9 kg express parcel billed 4.50 instead of 17.20. Net, the fees are 8.60 below the price list (2,873.30 billed against 2,881.90 expected). Because the errors run both ways, the bill can't be accepted as it stands. Each mismatched parcel needs checking against its record before the overcharges are refunded or the undercharges are collected.

The data itself is clean: no duplicate IDs, all weights are 19.7 kg or less, and all dates fall in November 2026. I did not modify either file.