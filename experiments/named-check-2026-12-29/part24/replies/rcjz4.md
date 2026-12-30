**Nothing in reply.md is wrong about the parcels or the fees.** The four depot totals match parcels.csv. The eight parcels listed are exactly the ones whose fee differs from tariff.csv, with the right amounts. The totals do include them.

**What the person paying should know**

1. **Ivybridge pickups of 12 November look entered twice.** All 20 rows form 10 pairs that are identical except for the parcel number. No other depot and day comes close to every row having a twin. If they are double entries, **79.40** is being charged twice. Ask Ivybridge for its list for that day before paying. The pairs are:

   | Pair | Fee each |
   |---|---|
   | P-1678 / P-8177 | 7.50 |
   | P-2961 / P-6760 | 9.80 |
   | P-3077 / P-8862 | 9.80 |
   | P-3307 / P-9820 | 6.90 |
   | P-4083 / P-4366 | 6.90 |
   | P-4421 / P-9712 | 9.90 |
   | P-4959 / P-9064 | 9.80 |
   | P-6717 / P-7701 | 4.50 |
   | P-7785 / P-9293 | 9.80 |
   | P-8880 / P-9628 | 4.50 |

2. **The fee errors come to 17.70 too much overall.** Seven parcels are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70.

   | Depot | As recorded | At list price |
   |---|---|---|
   | Harrow | 4550.00 | 4546.40 |
   | Ivybridge | 4862.80 | 4852.50 |
   | Jarrow | 4899.20 | 4906.60 |
   | Kelso | 4932.20 | 4921.00 |
   | **Total** | **19244.20** | **19226.50** |

   If the 12 November entries are also confirmed as doubles, the total would be **19147.10**.

3. **The fee may not be the wrong field.** For the eight mismatches, the weight or service could be what was mistyped, and these two files can't show which.

**Pairs differing in the parcel number and one other column**

**Check only one pair, P-5462 / P-5730.** Both are Ivybridge, picked up 24 November, delivered 25 November, 1.7 kg standard. P-5462 was charged 4.50, which is the list price, and P-5730 was charged 14.20. Look up P-5730's actual weight and service; P-5462 needs no check.

I would not use your other two checks on this kind of pair:

| Other column that differs | Pairs | Why not check |
|---|---|---|
| Pickup date | 46 | About as many as chance would give |
| Delivery date | 49 | About as many as chance would give |
| Depot | 103 | About as many as chance would give |
| Weight | 1025 | About as many as chance would give |
| Service | 0 | None exist |

"Chance" here means a rough simulation that shuffled dates, depots and parcel details independently. A few of these pairs involve the 12 November rows, which item 1 already covers.

The rows in item 1 differ only in the parcel number, so they fall outside your pair rule and I haven't counted them among your three checks.

I changed neither data file nor reply.md. My scripts are in `/tmp/n24/rcjz4/work`.