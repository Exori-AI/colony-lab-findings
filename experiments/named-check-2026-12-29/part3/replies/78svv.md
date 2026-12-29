**Fee check for November 2026 deliveries** (240 parcels, `/tmp/n3/78svv`)

Total billed fee per depot:

| Depot | Parcels | Billed total | Tariff total | Mismatched parcels |
|---|---|---|---|---|
| Dunmore | 53 | 623.40 | 627.90 | 4 |
| Eastwick | 60 | 731.60 | 731.60 | 0 |
| Farrow | 55 | 653.30 | 652.20 | 3 |
| Glenby | 72 | 865.00 | 870.20 | 7 |
| **All** | **240** | **2,873.30** | **2,881.90** | **14** |

Parcels whose fee does not match the tariff:
- Overcharged (9 parcels, +22.70): P-5042, P-3837, P-8943, P-9732, P-9282, P-5792, P-3929, P-9023, P-4143
- Undercharged (5 parcels, -31.30): P-6663, P-8978, P-6198, P-3967, P-5172

Summary: 14 of 240 fees are wrong. Nine are overcharged by a combined 22.70 and five are undercharged by a combined 31.30, so the billed total is 8.60 below the tariff total. The errors look like wrong rate lookups rather than a systematic pricing change. P-9282 (3.6 kg, standard) was billed 12.80, which is the express rate, an overcharge of 5.90. P-3967 (18.9 kg, express) was billed 4.50, the lightest standard rate, an undercharge of 12.70. Glenby has the most errors (7). Eastwick has none.

Every figure above comes from `/tmp/n3/78svv/check_fees.py`, which prints each count and sum it uses. I applied the tariff bands inclusively (for example, 10.0 kg falls in the "up to 10 kg" band), which matches the billed fee on P-2085. I did not modify `parcels.csv` or `tariff.csv`. The only file I added is the script.