**No sentence in reply.md is wrong about the parcels or the fees.** The four depot totals match parcels.csv. The eight listed parcels are the only ones whose fee differs from the price list, and both figures are right for each. The totals do include them.

**What the text leaves out**

1. **Ivybridge parcels picked up on 12 November may have been entered twice.** There are 20 rows, and they form 10 pairs that match in everything except the parcel number:

   | Pair | Weight (kg), service | Fee each |
   |---|---|---|
   | P-1678 / P-8177 | 1.0 express | 7.50 |
   | P-2961 / P-6760 | 7.9 standard | 9.80 |
   | P-8880 / P-9628 | 0.3 standard | 4.50 |
   | P-3307 / P-9820 | 3.3 standard | 6.90 |
   | P-4083 / P-4366 | 3.6 standard | 6.90 |
   | P-4959 / P-9064 | 6.7 standard | 9.80 |
   | P-3077 / P-8862 | 9.6 standard | 9.80 |
   | P-4421 / P-9712 | 4.7 express | 9.90 |
   | P-6717 / P-7701 | 0.6 standard | 4.50 |
   | P-7785 / P-9293 | 7.9 standard | 9.80 |

   By chance you would expect fewer than one such pair on that day. One copy of each comes to **79.40**. The files can't prove these are double charges, so ask for proof of 20 separate deliveries before paying for them. It is one query about one batch.

2. **The net effect of the eight wrong fees.** Seven are overcharged by 30.40 in total and one (P-2550) is undercharged by 12.70, so the net overcharge is **17.70**.

| Depot | As recorded | At list price |
|---|---|---|
| Harrow | 4550.00 | 4546.40 |
| Ivybridge | 4862.80 | 4852.50 |
| Jarrow | 4899.20 | 4906.60 |
| Kelso | 4932.20 | 4921.00 |
| **Total** | **19,244.20** | **19,226.50** |

If the 10 extra copies turn out to be double entries, the total at list price would be 19,147.10.

**Pairs that differ in the parcel number and one other column**

**Check only one pair, P-5462 / P-5730.** Both were picked up on 24 November and delivered on 25 November by Ivybridge, 1.7 kg standard. They differ only in fee: 4.50 against 14.20. P-5730 is the one to query. The list price is 4.50, so either the fee is wrong or the recorded weight is (14.20 is the price for 10 to 20 kg).

**The other pairs of this kind are not worth your time:**

| Differ only in | Pairs |
|---|---|
| Pickup date | 46 |
| Delivery date | 49 |
| Depot | 103 |
| Weight | 1,025 |
| Service | 0 |

With the 12 November batch set aside, the numbers for dates, depot and weight are about what chance would give with this many parcels. So I would not use your other two checks on them.

The 10 pairs in point 1 differ only in the parcel number, so they are not among your three. There are other fully matching pairs on other days, but their number is close to chance, so I would leave them.

I changed none of your files. My two check scripts are `check.py` and `chance.py` in `/tmp/n24/6hkzx/work`.