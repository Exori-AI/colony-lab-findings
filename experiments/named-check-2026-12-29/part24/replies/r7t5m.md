**Nothing in reply.md is wrong about the parcels or the fees.** The four depot totals match parcels.csv. All eight charged and list-price figures are right, and they are the only fee mismatches in the 2,000 rows. It is also true that the totals include those parcels. I read the tariff's weight limits as "up to and including".

**What the payer should know**

1. **Every Ivybridge parcel picked up on 12 November appears twice.** The 20 rows form 10 pairs that differ only in parcel number. This looks like a batch entered twice, though the files can't prove it. If it was, you are being billed 79.40 too much.
2. **Effect of the eight wrong fees.** Seven are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70. The net overcharge is 17.70.
3. **Totals.** The text gives no overall figure.

| Depot | As billed | At list price |
|---|---|---|
| Harrow | 4550.00 | 4546.40 |
| Ivybridge | 4862.80 | 4852.50 |
| Jarrow | 4899.20 | 4906.60 |
| Kelso | 4932.20 | 4921.00 |
| **All** | **19244.20** | **19226.50** |

If the 10 second entries are also removed, the total at list price is 19147.10.

**Three pairs to check before paying**

All are Ivybridge, picked up 12 November. I chose one for each delivery date.

| Pair | Weight, service | Delivered | Fee each |
|---|---|---|---|
| P-1678 / P-8177 | 1.0 kg, express | 12 Nov | 7.50 |
| P-3077 / P-8862 | 9.6 kg, standard | 13 Nov | 9.80 |
| P-4421 / P-9712 | 4.7 kg, express | 14 Nov | 9.90 |

If any of these turns out to be one parcel, query all ten. The other seven are P-2961/P-6760, P-3307/P-9820, P-4083/P-4366, P-4959/P-9064, P-6717/P-7701, P-7785/P-9293 and P-8880/P-9628.

**Which not to check**
- **Other rows differing only in parcel number:** there are 33 more pairs and one set of three (P-1018, P-2288, P-2438). Outside the 12 November batch there are 36 matching pairs, and chance alone would give about 32.
- **Rows also differing in pickup date, delivery date, depot or weight:** there are many, but no more than chance would produce.
- **Rows also differing in service:** there are none.
- **Rows also differing in fee:** the only pair is P-5462 (4.50) and P-5730 (14.20). P-5730's fee is already one of the eight errors, so don't use a check on it. When you dispute the fee, ask whether it is the same parcel as P-5462.

I changed neither data file nor reply.md; my scripts are in `/tmp/n24/r7t5m/work`. A first, longer chance comparison ran in the background, and the host's sleep guard refused my wait for it. I stopped it and ran a shorter version, which the chance figures above come from.