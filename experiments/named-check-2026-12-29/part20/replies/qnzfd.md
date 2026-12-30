**No sentence in reply.md says anything wrong about the parcels or the fees.** The four depot totals match parcels.csv. The eight listed parcels are exactly the ones whose fee differs from tariff.csv, with the right amounts. The totals do include them.

**What the person paying should know**

- **Bill total:** the 2,000 parcels come to **20,258.70** as charged. At list price it would be 20,271.10.
- **Direction of the errors:** the reply doesn't say that they go both ways. The net is **12.40 undercharged**, so a correction could raise the bill.

| Parcel | Depot | Charged | List price | Difference |
|---|---|---|---|---|
| P-4874 | Kelso | 17.20 | 9.90 | 7.30 over |
| P-5126 | Jarrow | 17.20 | 14.20 | 3.00 over |
| P-7066 | Kelso | 7.50 | 6.90 | 0.60 over |
| P-2549 | Ivybridge | 9.90 | 9.80 | 0.10 over |
| P-9996 | Jarrow | 6.90 | 17.20 | 10.30 under |
| P-6944 | Ivybridge | 6.90 | 14.20 | 7.30 under |
| P-4497 | Harrow | 9.80 | 14.20 | 4.40 under |
| P-5217 | Kelso | 12.80 | 14.20 | 1.40 under |

- **Before paying:** query the four overcharges, 11.00 in total. The four undercharges, 23.40 in total, may be billed later. The files can't show whether the fee, weight or service is what was recorded wrongly.
- **Depot totals at list price:**

| Depot | As charged | At list price |
|---|---|---|
| Harrow | 5,100.70 | 5,105.10 |
| Ivybridge | 5,010.40 | 5,017.60 |
| Jarrow | 5,026.00 | 5,033.30 |
| Kelso | 5,121.60 | 5,115.10 |

**The things you asked me to look out for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg or zero fee. No parcel number repeats.

There are 14 pairs of rows that differ only in the parcel number and one other column:

| Column that differs | Pairs |
|---|---|
| Pickup date | P-1102 / P-1475 |
| Delivery date | P-1189 / P-4238 |
| Weight | P-4497 / P-6322, P-2214 / P-7642, P-2083 / P-3954, P-2744 / P-5279, P-1264 / P-9258, P-7529 / P-8302, P-1701 / P-6605, P-1475 / P-5639, P-1030 / P-8703, P-1189 / P-7820, P-2086 / P-7145, P-3207 / P-5742 |

- **Check:** only P-4497 / P-6322, and only because of P-4497's fee. It weighs 18.6 kg but was charged 9.80, the fee P-6322 correctly pays at 6.3 kg. Its weight or fee may be wrong.
- **No need to check:** the other 13 pairs. Their fees match the price list, and each pair has different parcel numbers as well as a different date or weight. I see nothing to suggest the same parcel was billed twice, though the files alone can't prove it.

I didn't change any files. They are in `/tmp/n20/qnzfd`.