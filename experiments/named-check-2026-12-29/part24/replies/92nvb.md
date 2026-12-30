**No sentence in reply.md says anything wrong about the parcels or the fees.** The four depot totals match parcels.csv. The eight listed parcels are all the ones charged differently from tariff.csv, with the correct amounts, and the totals do include them.

**What it leaves out**

1. **Ivybridge, picked up 12 November, looks entered twice.** All 20 rows form 10 pairs that are identical apart from the parcel number. No other depot and day is like this. Ask for proof that there were 20 parcels, not 10, before paying. The second copies come to 79.40.

   | Pair | Pair |
   |---|---|
   | P-1678 / P-8177 | P-4083 / P-4366 |
   | P-2961 / P-6760 | P-4959 / P-9064 |
   | P-8880 / P-9628 | P-3077 / P-8862 |
   | P-3307 / P-9820 | P-6717 / P-7701 |
   | P-4421 / P-9712 | P-7785 / P-9293 |

2. **The effect of the wrong fees.** Seven parcels are overcharged by 30.40 in total and one (P-2550) is undercharged by 12.70, so you are billed 17.70 too much. The total as billed is 19,244.20, and at list prices it is 19,226.50. If the 10 second copies are also removed, it is 19,147.10.

3. **No pickups are recorded on 29 or 30 November.** Check whether there were any, in case they are missing or will be billed later.

**Pairs that differ in the parcel number and one other column**

**Check only this one before paying.** It is the only pair that differs in the fee.

| Parcel | Picked up | Delivered | Depot | Weight (kg) | Service | Fee |
|---|---|---|---|---|---|---|
| P-5462 | 24 Nov | 25 Nov | Ivybridge | 1.7 | standard | 4.50 |
| P-5730 | 24 Nov | 25 Nov | Ivybridge | 1.7 | standard | 14.20 |

P-5730 should be 4.50 at list price. Ask whether it is a real second parcel. If it is, you are owed 9.70; if it is a double entry, the whole 14.20 should come off.

**I would not spend your other two checks on the rest.** No pair differs only in service, and the other kinds are about as common as chance would produce:

| Differ only in (besides number) | Pairs found | Usual range by chance |
|---|---|---|
| Pickup date | 46 | 37 to 64 |
| Delivery date | 49 | 39 to 68 |
| Depot | 103 | 79 to 115 |
| Weight | 1,025 | 975 to 1,098 |

The ranges come from 300 random reshuffles of the data, so they are an estimate. They don't prove each of those pairs is genuine, but nothing singles any of them out.

Outside the Ivybridge batch there are also 36 pairs identical apart from the number. With this many small parcels some matches are expected, so I would not query them.

I changed none of your files; my scripts are in `/tmp/n24/92nvb/work`.