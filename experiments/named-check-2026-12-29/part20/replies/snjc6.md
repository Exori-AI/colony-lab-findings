**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match parcels.csv. The eight listed parcels have the stated fees and price-list fees, and no other parcel differs from the price list. The totals do include those eight.

**What the person paying should know**
- **Overall:** there are 2,000 parcels, recorded at 20,258.70 in total. At price-list fees it would be 20,271.10, so the recorded total is 12.40 lower.
- **The differences go both ways:**

| Direction | Parcels (difference) | Total |
|---|---|---|
| Charged too much | P-4874 (7.30), P-5126 (3.00), P-7066 (0.60), P-2549 (0.10) | 11.00 |
| Charged too little | P-9996 (10.30), P-6944 (7.30), P-4497 (4.40), P-5217 (1.40) | 23.40 |

- **Before paying:** query the four overcharges. The four undercharges might be billed later.
- **By depot, at price-list fees:**

| Depot | Recorded | At price list |
|---|---|---|
| Harrow | 5100.70 | 5105.10 |
| Ivybridge | 5010.40 | 5017.60 |
| Jarrow | 5026.00 | 5033.30 |
| Kelso | 5121.60 | 5115.10 |

- **Look-alike rows:** 14 pairs differ only in the parcel number and one other column, and reply.md doesn't mention them. They could be double billing or just similar parcels; the files can't show which.

**The three pairs to check before paying**

I chose these because the differing value is very close, as it might be if one parcel had been entered twice.

| Pair | The difference | Same in both rows | Fee at stake if billed twice |
|---|---|---|---|
| P-2214 / P-7642 | 17.4 kg and 17.3 kg | picked up 2 Nov, delivered 3 Nov, Kelso, standard | 14.20 |
| P-1102 / P-1475 | picked up 16 Nov and 17 Nov | delivered 18 Nov, Harrow, 11.7 kg, standard | 14.20 |
| P-1189 / P-4238 | delivered 21 Nov and 20 Nov | picked up 19 Nov, Harrow, 17.6 kg, express | 17.20 |

Ask for separate proof of pickup and delivery for each parcel number.

**The other 11 pairs: leave these unchecked.** They differ only in weight. If you get time for a fourth, take P-1189 / P-7820 (17.6 and 17.0 kg). The rest are 1.5 kg or more apart:
- P-2083 / P-3954
- P-4497 / P-6322
- P-2744 / P-5279
- P-1264 / P-9258
- P-7529 / P-8302
- P-1701 / P-6605
- P-1475 / P-5639
- P-1030 / P-8703
- P-2086 / P-7145
- P-3207 / P-5742

When you query P-4497's fee, also confirm its weight. It is recorded as 18.6 kg but charged 9.80, which would be right for P-6322's 6.3 kg. So the weight could be the error rather than the fee.

**Other things you asked me to look for:** I found none of these:
- a zero weight or a missing value
- a date outside November
- a depot spelled two ways
- a service that isn't in the price list
- a parcel heavier than the price list covers (the heaviest is 19.8 kg, and the list goes to 20)
- a fee of zero

I didn't change any file. The files are in `/tmp/n20/snjc6/`.