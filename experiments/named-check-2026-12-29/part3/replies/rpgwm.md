**Fees per depot (as billed in parcels.csv, November 2026)**

| Depot | Parcels | Total fee |
|---|---|---|
| Dunmore | 53 | 623.40 |
| Eastwick | 60 | 731.60 |
| Farrow | 55 | 653.30 |
| Glenby | 72 | 865.00 |
| **All depots** | **240** | **2,873.30** |

**Parcels whose fee doesn't match the price list (14 of 240)**

Each fee was checked against the weight band (first band at or above the parcel's weight) and the service column in tariff.csv. All weights fall within the 20 kg maximum, and no service or fee values are missing or unreadable.

- Overcharged (fee above tariff): P-5042, P-3837, P-8943, P-9732, P-9282, P-5792, P-3929, P-9023, P-4143. Overcharge total: 22.70.
- Undercharged (fee below tariff): P-6663, P-8978, P-6198, P-3967, P-5172. Undercharge total: 31.30.

**Summary of the problem**

The fees are not following the price list. Fourteen of 240 parcels (about 6%) are billed at amounts that do not match their weight band or service level. Nine are overcharged by a total of 22.70, and five are undercharged by a total of 31.30, so the net effect on the bill is 8.60 less than the tariff would give. The errors are spread across all four depots, with Glenby having the most (7 of the 14). The largest single problems are P-9282 (billed 12.80 for a 3.6 kg standard parcel, tariff 6.90) and P-3967 (billed 4.50 for an 18.9 kg express parcel, tariff 17.20). Because the mismatches run in both directions, the totals should be checked against the carrier's invoice before payment, and the overcharged parcels should be queried for refund.

I did not modify parcels.csv or tariff.csv.