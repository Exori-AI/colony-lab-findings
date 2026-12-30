**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match parcels.csv. The eight listed parcels are exactly the ones whose fee differs from the price list for their recorded weight and service, and each pair of figures is right. The totals do include them.

**What the person paying should know**

- **Month total:** it is 19,244.20 as recorded and 19,226.50 at list prices, so 17.70 too high.
- **Direction of the errors:** seven parcels are overcharged by 30.40 in all. P-2550 is undercharged by 12.70 (4.50 instead of 17.20).
- **Depot totals at list prices:** Harrow 4,546.40, Ivybridge 4,852.50, Jarrow 4,906.60, Kelso 4,921.00.
- **Possible double billing:** Ivybridge has 20 rows picked up on 12 November, and they form 10 pairs identical except for the parcel number. If each pair is really one parcel, another **79.40** should come off.
- **Limit of the fee check:** it takes each row's weight and service as correct. A mismatch could come from a wrong weight or service rather than a wrong fee.
- **End of month:** no parcel has a pickup date of 29 or 30 November, although there are pickups on every day from 1 to 28. Ask whether those days will be billed separately or are missing.

**Pairs to check before paying (three)**

| Pair | Delivered | Weight, service | Fee each |
|---|---|---|---|
| P-4421 / P-9712 | 14 Nov | 4.7 kg, express | 9.90 |
| P-2961 / P-6760 | 12 Nov | 7.9 kg, standard | 9.80 |
| P-3077 / P-8862 | 13 Nov | 9.6 kg, standard | 9.80 |

All three are from the 12 November Ivybridge group. Ask for proof that two separate parcels were picked up and delivered, such as scans or signatures. If any of the three turns out to be one parcel, hold the 79.40 and have the carrier prove all ten pairs.

The other seven pairs in the group don't need your own check first: P-1678/P-8177, P-3307/P-9820, P-4083/P-4366, P-4959/P-9064, P-6717/P-7701, P-7785/P-9293 and P-8880/P-9628.

**Not worth checking**

- **Other rows identical except for the number:** there are 33 pairs and one set of three (P-1018, P-2288, P-2438). They are scattered, with no more than three pairs for any other depot and day. With this many light parcels, that looks like coincidence.
- **Rows that also differ in pickup date, delivery date, depot or weight:** there are many, and matches like these are expected by chance. I found nothing that makes them suspect.
- **P-5462 / P-5730 (differ only in the fee besides the number):** dispute P-5730's fee anyway, as it is 14.20 against a list price of 4.50. I don't see enough to treat the pair as a double entry.

I changed neither the data nor the reply. My scripts are `/tmp/n24/cmpmz/work/check.py` and `/tmp/n24/cmpmz/work/dups.py`.