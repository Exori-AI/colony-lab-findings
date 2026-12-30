**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match parcels.csv. The eight parcels listed are exactly the ones whose fee differs from tariff.csv, with the right amounts, and the totals do include them. I read each weight band as including its upper limit.

## What the reply leaves out

**1. Jarrow on 21 November looks entered twice. This matters most.**
- There are 36 rows for that depot and pickup day. Other depot-days have 9 to 25.
- All 36 pair off into rows that are identical except for the parcel number.
- Identical rows do turn up by chance elsewhere, but not for every parcel a depot picked up in a day.
- If it is double entry, 18 rows worth **156.80** shouldn't be paid. Jarrow would be 4632.60 instead of 4789.40.

Ask for Jarrow's collection records for that day and see whether they show 18 parcels or 36. Hold the 156.80 until you know. The file can't show which number in each pair is the real one.

| Pairs (number / number) | | |
|---|---|---|
| P-1170 / P-4603 | P-1386 / P-1985 | P-1573 / P-3015 |
| P-1607 / P-3807 | P-1736 / P-9327 | P-1934 / P-2015 |
| P-2762 / P-8042 | P-2866 / P-9112 | P-3194 / P-7661 |
| P-4045 / P-4499 | P-4178 / P-5260 | P-6271 / P-9511 |
| P-4711 / P-6836 | P-4722 / P-7584 | P-5126 / P-6976 |
| P-6210 / P-8953 | P-8431 / P-8877 | P-8727 / P-9479 |

(P-4178, P-5260, P-6271 and P-9511 are all identical, so how those four are paired is arbitrary.)

**2. The overall effect of the eight wrong fees**
- The recorded total is **19331.80**, and at list prices it would be 19343.30. Both include the possible duplicates.
- Six parcels were undercharged by 14.50 in all, and might be billed again later.
- Two were overcharged by 3.00 in all: P-2709 by 2.40 and P-6750 by 0.60. Query these.

**3. No pickups on 29 or 30 November.** The file has pickups from 1 to 28 November only, although other days, Sundays included, have 60 or more. Check whether those two days are missing or will be billed separately.

## Pairs differing in the parcel number and one other column

**Check only one pair: P-5363 / P-8731.** Both are Harrow, picked up and delivered 17 November, 8.1 kg, standard. One was charged 6.90 and the other 9.80.
- This is the only such pair where the fee differs. The price list says 9.80 for both.
- Ask whether P-5363's weight or service was recorded wrongly, and whether it is a separate parcel from P-8731.
- If it is a second entry of P-8731, don't pay its 6.90. If it is a real 8.1 kg parcel, it was undercharged by 2.90.

**Don't spend your other two checks.** The remaining pairs differ only in:

| Column that differs | Pairs |
|---|---|
| Weight | 997 |
| Depot | 103 |
| Delivery date | 53 |
| Pickup date | 37 |
| Service | none |

With 2000 parcels and few possible depots, dates and weights, near-matches like these are expected, and I saw nothing that makes any one of them more suspect. Your time is better spent on the Jarrow records.

I didn't change any files.