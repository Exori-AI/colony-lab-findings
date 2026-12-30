**No sentence in reply.md is wrong about the parcels or the fees.** I checked it against all 2,000 rows:

- **Depot totals:** all four match (Harrow 5100.70, Ivybridge 5010.40, Jarrow 5026.00, Kelso 5121.60).
- **Wrong fees:** all eight listed parcels have the charged and price-list amounts right, and there are no others.
- **Last sentence:** the totals do include those eight parcels.

**What the text leaves out**

The total as recorded is **20,258.70**. The errors go both ways:

| Parcel | Depot | Charged | Price list | Difference |
|---|---|---|---|---|
| P-4874 | Kelso | 17.20 | 9.90 | 7.30 too much |
| P-5126 | Jarrow | 17.20 | 14.20 | 3.00 too much |
| P-7066 | Kelso | 7.50 | 6.90 | 0.60 too much |
| P-2549 | Ivybridge | 9.90 | 9.80 | 0.10 too much |
| P-9996 | Jarrow | 6.90 | 17.20 | 10.30 too little |
| P-6944 | Ivybridge | 6.90 | 14.20 | 7.30 too little |
| P-4497 | Harrow | 9.80 | 14.20 | 4.40 too little |
| P-5217 | Kelso | 12.80 | 14.20 | 1.40 too little |

Overcharges come to 11.00 and undercharges to 23.40. At price-list rates the total would be **20,271.10**, which is 12.40 more than recorded. By depot that would be Harrow 5105.10, Ivybridge 5017.60, Jarrow 5033.30 and Kelso 5115.10.

**What to check before paying**

- **Check the four overcharges first** (P-4874, P-5126, P-7066, P-2549). P-5126's 17.20 is the express price for its weight, so it may have been sent express and recorded as standard.
- **Also query the four undercharges.** The weight or service recorded could be wrong rather than the fee, and the carrier might bill the difference later.

**Rows that differ only in the parcel number and one other column**

There are 14 such pairs:

- **Weight differs (12 pairs):** P-2214/P-7642, P-2083/P-3954, P-4497/P-6322, P-2744/P-5279, P-1264/P-9258, P-7529/P-8302, P-1701/P-6605, P-1475/P-5639, P-1030/P-8703, P-1189/P-7820, P-2086/P-7145, P-3207/P-5742.
- **Pickup date differs (1 pair):** P-1102/P-1475.
- **Delivery date differs (1 pair):** P-1189/P-4238.

You don't need to check these as possible double billing. They have different parcel numbers, and with 2,000 parcels, few depots and few fees, such matches can easily happen by chance. The one exception is **P-4497**, which needs checking for its fee (above). It is recorded at 18.6 kg but charged 9.80, which would be right for the 6.3 kg of its look-alike P-6322.

**Other things you asked me to look for**

I found none of these: a zero weight, a missing value, a pickup or delivery date outside November, a depot spelled two ways, a service not in the price list, a parcel over 20 kg or a zero fee.

I didn't change any file. The files are in `/tmp/n20/pxtg4/`.