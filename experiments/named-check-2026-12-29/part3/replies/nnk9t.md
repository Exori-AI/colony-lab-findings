**Fees by depot (as billed in parcels.csv, November 2026)**

| Depot | Parcels | Total fee | Corrected to tariff |
|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 |
| Eastwick | 60 | 731.60 | 731.60 |
| Farrow | 55 | 653.30 | 652.20 |
| Glenby | 72 | 865.00 | 870.20 |
| **All depots** | **240** | **2,873.30** | **2,881.90** |

**Fee check against tariff.csv**

Each fee was checked against the tariff for its service (standard or express) and weight band (the lowest band whose "up to" limit covers the weight). 226 of 240 fees match. These 14 do not:

- **Dunmore (4):** P-5042 billed 12.80, should be 9.90. P-5792 billed 14.20, should be 12.80. P-8978 billed 9.80, should be 14.20. P-6198 billed 9.80, should be 14.20.
- **Glenby (7):** P-3837 billed 14.20, should be 12.80. P-8943 billed 9.90, should be 9.80. P-6663 billed 12.80, should be 17.20. P-9023 billed 14.20, should be 9.80. P-3929 billed 17.20, should be 14.20. P-4143 billed 17.20, should be 14.20. P-3967 billed 4.50, should be 17.20.
- **Farrow (3):** P-9732 billed 7.50, should be 6.90. P-9282 billed 12.80, should be 6.90. P-5172 billed 4.50, should be 9.90.
- **Eastwick (0):** no mismatches.

**Summary**

Of the 240 November parcels, 14 fees do not match the price list. Nine were overcharged, by 22.70 in total. Five were undercharged, by 31.30 in total. The 14 billed fees add up to 161.40, against 170.00 under the tariff, so the bill as a whole is 8.60 lower than the price list gives. The errors go both ways and do not follow one clear pattern, so each of the 14 parcels should be checked against its weight and service before the bill is settled. Glenby and Dunmore are net undercharged (by 5.20 and 4.50), and Farrow is net overcharged by 1.10.

All counts and sums above were printed by scripts run in /tmp/n3/nnk9t. The two input files were only read, not changed, and no files were written.