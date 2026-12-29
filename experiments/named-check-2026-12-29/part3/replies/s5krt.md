Per-depot totals, the list of mismatched fees, and a summary are below. The figures come from one script run that printed every count and sum used here. I did not modify `parcels.csv` or `tariff.csv`, and the script ran from stdin, so no files were written.

**Total fee per depot (as charged, 240 parcels)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Fees that do not match the price list (14 parcels)**

Each fee was checked against the weight band and service in `tariff.csv`. Band limits were treated as inclusive ("up to 2 kg" includes 2.0 kg).

- Dunmore: P-5042, P-5792, P-8978, P-6198
- Eastwick: none
- Farrow: P-9732, P-9282, P-5172
- Glenby: P-3837, P-8943, P-6663, P-3929, P-9023, P-4143, P-3967

The 14 parcels are P-5042, P-3837, P-8943, P-6663, P-9732, P-9282, P-5792, P-8978, P-3929, P-9023, P-4143, P-6198, P-3967 and P-5172.

**Summary of the fee problems**

Fourteen of 240 fees (226 match) differ from the price list. Nine parcels were overcharged by a total of 22.70. Five were undercharged by a total of 31.30. Overall the charged fees (2,873.30) are 8.60 below the tariff-expected total (2,881.90), but that net figure hides the overcharges. The nine overcharges, such as P-9282 (3.6 kg standard charged 12.80 instead of 6.90) and P-5042 (2.5 kg express charged 12.80 instead of 9.90), are the amounts to dispute. The five undercharges, such as P-3967 (18.9 kg express charged 4.50 instead of 17.20) and P-5172 (2.2 kg express charged 4.50 instead of 9.90), should be expected to appear as later corrections. Glenby has the most mismatches (7), followed by Dunmore (4) and Farrow (3). Eastwick has none.

Sources: `/tmp/n3/s5krt/parcels.csv`, `/tmp/n3/s5krt/tariff.csv`