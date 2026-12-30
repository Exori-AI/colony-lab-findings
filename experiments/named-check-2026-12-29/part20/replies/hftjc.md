**No sentence in reply.md says anything wrong about the parcels or the fees.** I checked all 2,000 rows against tariff.csv, reading each weight band as including its upper limit. The four depot totals are correct. The eight parcels listed are the only ones whose fee differs from the price list, and each charged and list fee is right. The totals do include them. I changed no files.

**What it leaves out**
- **Overall total:** the recorded fees come to 20,258.70. At list prices they would be 20,271.10, so on balance we were charged 12.40 less.
- **Overcharged, 11.00 in total (query these before paying):**

| Parcel | Weight and service | Charged | List | Over by |
|---|---|---|---|---|
| P-4874 | 3.3 kg express | 17.20 | 9.90 | 7.30 |
| P-5126 | 14.7 kg standard | 17.20 | 14.20 | 3.00 |
| P-7066 | 4.2 kg standard | 7.50 | 6.90 | 0.60 |
| P-2549 | 5.7 kg standard | 9.90 | 9.80 | 0.10 |

- **Undercharged, 23.40 in total (a corrected charge could follow):** P-9996 by 10.30, P-6944 by 7.30, P-4497 by 4.40 and P-5217 by 1.40.
- **Possible recording errors:** a wrong fee could also mean the weight or service was entered wrongly. For example, P-5126's 17.20 is the express price for its weight, so check whether it was sent express.
- **Depot totals at list prices:**

| Depot | Recorded | At list prices |
|---|---|---|
| Harrow | 5,100.70 | 5,105.10 |
| Ivybridge | 5,010.40 | 5,017.60 |
| Jarrow | 5,026.00 | 5,033.30 |
| Kelso | 5,121.60 | 5,115.10 |

**The other things you asked me to look for**

I found no zero weights, missing values, dates outside November, depots spelled two ways, services missing from the price list, parcels over 20 kg or zero fees.

There are 14 pairs of rows that differ only in the parcel number and one other column. I wouldn't hold payment for any of them just because they look alike. All have different parcel numbers, and with this many parcels some near-matches are likely by chance.

| Differs in | Pairs | Check before paying? |
|---|---|---|
| Weight | P-4497 / P-6322 | **P-4497 only**, because of its fee: 18.6 kg charged 9.80. P-6322 needs no check. |
| Weight | P-2214 / P-7642, P-2083 / P-3954, P-2744 / P-5279, P-1264 / P-9258, P-7529 / P-8302, P-1701 / P-6605, P-1475 / P-5639, P-1030 / P-8703, P-1189 / P-7820, P-2086 / P-7145, P-3207 / P-5742 | No |
| Pick-up date | P-1102 / P-1475 | No |
| Delivery date | P-1189 / P-4238 | No |

The last two pairs have identical weights, so they are the closest to looking like double entries. If you want extra reassurance, proof of delivery would settle them.

The files are in `/tmp/n20/hftjc/`.