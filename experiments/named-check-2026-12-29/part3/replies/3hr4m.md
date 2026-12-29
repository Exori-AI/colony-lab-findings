Both checks are done. The script printed every count and sum, and I cross-checked the totals by hand: depot figures add to the grand totals, and the over- and undercharges net to the difference.

**November 2026 delivery fees: depot totals and tariff check**

Fees charged per depot, covering all 240 parcels:

| Depot | Parcels | Fees charged | Tariff total | Mismatched parcels |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | 4 |
| Eastwick | 60 | 731.60 | 731.60 | 0 |
| Glenby | 72 | 865.00 | 870.20 | 7 |
| Farrow | 55 | 653.30 | 652.20 | 3 |
| **All depots** | **240** | **2,873.30** | **2,881.90** | **14** |

**Parcels whose fee does not match the price list (14 of 240):**

- Overcharged, 9 parcels, +22.70 in total: P-5042, P-3837, P-8943, P-9732, P-9282, P-5792, P-3929, P-9023, P-4143
- Undercharged, 5 parcels, -31.30 in total: P-6663, P-8978, P-6198, P-3967, P-5172

**Summary:** 226 of 240 parcels are billed correctly, and the 14 that are not account for about 6% of parcels. The overcharges total 22.70, the largest being P-9282 (3.6 kg standard, charged 12.80 against a tariff of 6.90). The undercharges total 31.30, the largest being P-3967 (18.9 kg express, charged 4.50 against a tariff of 17.20). Net, the fees charged are 8.60 below the tariff total, but that hides the errors. The overcharges are the amounts to dispute, and the undercharges may be re-billed if the carrier corrects them. Glenby has the most errors, with 7 parcels.

Notes: the bands are "up to" limits, so a weight sitting exactly on a limit falls in the lower band. Only 10.0 kg parcels hit a limit, and those match the tariff. The check script is at `/tmp/n3/3hr4m/check_fees.py` and prints all the counts and sums above. Running it again reproduces them. `parcels.csv` and `tariff.csv` were not modified.