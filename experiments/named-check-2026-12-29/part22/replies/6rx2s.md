**No sentence in `reply.md` says anything wrong about the parcels or the fees.** All four depot totals match `parcels.csv`. The eight parcels listed are the only ones charged differently from the price list, and each charged and list fee is right. The totals do include them.

**What it leaves out**

- **Overall total:** the fees as recorded add up to 20,217.50 for 1,997 parcels. At list price it would be 20,229.90.
- **Direction of the errors:**

| Charged too much | By | Charged too little | By |
|---|---|---|---|
| P-4874 | 7.30 | P-9996 | 10.30 |
| P-5126 | 3.00 | P-6944 | 7.30 |
| P-7066 | 0.60 | P-4497 | 4.40 |
| P-2549 | 0.10 | P-5217 | 1.40 |
| **Total** | **11.00** | **Total** | **23.40** |

  Query the four overcharges before paying. The undercharges leave the bill 23.40 below list on those parcels, and might be billed later.
- **Depot totals at list price:** Harrow 5063.90, Ivybridge 5017.60, Jarrow 5033.30, Kelso 5115.10.
- **Similar rows:** nine pairs differ only in parcel number and weight. No two rows differ in the parcel number alone.

**The three pairs to check**

I picked the pairs with the closest weights, on the view that a parcel entered twice would most likely show nearly the same weight.

| Pair | Picked up, depot, service | Weights (kg) | Fee on each |
|---|---|---|---|
| P-2214 / P-7642 | 2 Nov, Kelso, standard | 17.4 / 17.3 | 14.20 |
| P-2083 / P-3954 | 4 Nov, Ivybridge, express | 14.3 / 15.8 | 17.20 |
| P-1701 / P-6605 | 16 Nov, Kelso, standard | 6.8 / 8.3 | 9.80 |

Ask for a separate pickup or delivery record for each parcel number. These may well be six real parcels, since the weights differ. Only the first pair is very close.

**Pairs not to spend your time on.** This is a matter of priority; I have not shown they are correct.

- P-3207 / P-5742 (1.6 kg apart, only just behind the last two above)
- P-7529 / P-8302 (2.2 kg)
- P-2744 / P-5279 (3.0 kg)
- P-1030 / P-8703 (3.2 kg)
- P-2086 / P-7145 (3.3 kg)
- P-1264 / P-9258 (6.6 kg)

**Nothing found for the other warning signs:** no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg (the heaviest is 19.8 kg) or zero fee.

I changed no files. They are in `/tmp/n22/6rx2s/`.