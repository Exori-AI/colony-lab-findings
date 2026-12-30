**reply.md has no wrong sentences about the parcels or the fees.** All four depot totals match parcels.csv. The eight listed parcels are exactly the ones whose fee differs from tariff.csv, with the right charged and list amounts. The totals do include them.

**What the text leaves out**

1. **Possible double billing at Jarrow on 21 November. This is the main thing to settle before paying.**
   - That day has 36 Jarrow rows, about twice Jarrow's daily average of 18.
   - Every one has a twin that is identical except for the parcel number.
   - If the day was entered twice, the overcharge is **156.80** (half of 313.60).
   - The files can't prove it, so ask the carrier or depot for proof of delivery for that day.

   The matching rows (the group of four could be two parcels, each entered twice):

   - P-1170/P-4603, P-1386/P-1985, P-1573/P-3015, P-1607/P-3807
   - P-1736/P-9327, P-1934/P-2015, P-2762/P-8042, P-2866/P-9112
   - P-3194/P-7661, P-4045/P-4499, P-4711/P-6836, P-4722/P-7584
   - P-5126/P-6976, P-6210/P-8953, P-8431/P-8877, P-8727/P-9479
   - P-4178/P-5260/P-6271/P-9511

2. **The net effect of the eight wrong fees is 11.50 less than list price.** Six are undercharged by 14.50 in total and two overcharged by 3.00 (P-6750 by 0.60, P-2709 by 2.40).
3. **The overall total** is 19,331.80 for 2,000 parcels. At list price it would be 19,343.30, before any correction for double entries.
4. **No parcels were picked up on 29 or 30 November.** If you shipped on those days, check whether they will be billed separately.

**Pairs that differ in the parcel number and one other column**

**Check only one pair, P-5363 and P-8731.** Both are Harrow, 17 November, 8.1 kg, standard, but one is charged 6.90 and the other 9.80. The price list says 9.80, so P-5363 looks undercharged by 2.90. The thing to confirm is its weight: 6.90 would be right if it really weighed over 2 kg and no more than 5 kg. Little money is at stake.

**Don't spend time on the others:**

| Column that differs | Pairs | Why not |
|---|---|---|
| Pickup date | 37 | Likely coincidence with this many similar parcels |
| Delivery date | 53 | Same |
| Depot | 103 | Same |
| Weight | 997 | Ordinary different parcels |
| Service | 0 | None to check |

Rows that differ only in the parcel number also occur on other days (30 groups). They are scattered, so I take them as likely coincidence, unlike the Jarrow day.

I didn't change any files. They are in `/tmp/n23/7mvc8/`.