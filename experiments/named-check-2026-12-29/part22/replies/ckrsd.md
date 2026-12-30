**Nothing in `reply.md` says anything wrong about the parcels or the fees.** All four depot totals match `parcels.csv`. The eight listed parcels are the only ones whose fee differs from the price list, and both amounts are right for each. The totals do include them.

**What the person paying should know**

- **Total:** 1,997 parcels, 20,217.50 as charged. At price-list fees it would be 20,229.90, so the net charge is 12.40 too low.
- **The errors go both ways:**

| Direction | Parcels (difference) | Sum |
|---|---|---|
| Overcharged | P-4874 (7.30), P-5126 (3.00), P-7066 (0.60), P-2549 (0.10) | 11.00 |
| Undercharged | P-9996 (10.30), P-6944 (7.30), P-4497 (4.40), P-5217 (1.40) | 23.40 |

- **Depot totals at price-list fees:** Harrow 5,063.90, Ivybridge 5,017.60, Jarrow 5,033.30, Kelso 5,115.10.
- **Cause of the differences:** the comparison relies on the recorded weight and service. It can't tell whether the fee or one of those is wrong. Query the four overcharges before paying, and expect the supplier may raise the four undercharges.
- **No pickups on 29 or 30 November:** every day from 1 to 28 has 65 to 78. Ask whether nothing was sent, the file is incomplete or those parcels will be billed later.
- **One very slow delivery:** P-5585 (Jarrow) was picked up 5 November and delivered 25 November. All the others took 0 to 2 days. Its fee is correct, but check whether it was late or a date is wrong.

**Rows to check before paying**

I would check only **one pair: P-2214 (17.4 kg) and P-7642 (17.3 kg)**. Both are Kelso, standard, picked up 2 November, delivered 3 November, at 14.20. Ask for proof that these were two parcels. If one is a double entry, 14.20 comes off. It could easily be coincidence.

I would not check the other eight pairs that differ only in parcel number and weight. Their weights are 1.5 to 6.6 kg apart, so they look like separate parcels:

- P-2083 / P-3954
- P-2744 / P-5279
- P-1264 / P-9258
- P-7529 / P-8302
- P-1701 / P-6605
- P-1030 / P-8703
- P-2086 / P-7145
- P-3207 / P-5742

No pairs differ only in parcel number and a date, depot, service or fee, and no rows are identical apart from the parcel number.

**Other things you asked me to look for:** I found no zero weights, missing values, dates outside November, depots spelled two ways, services missing from the price list, parcels over 20 kg or zero fees.

I didn't change any file in `/tmp/n22/ckrsd`. My one scratch script is outside it, at `/tmp/n22_an.py`.