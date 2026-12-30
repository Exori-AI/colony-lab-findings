**No sentence in `reply.md` says anything wrong about the parcels or the fees.** I recomputed all 180 rows against `tariff.csv`. The four depot totals match, the eight parcels listed have the fees and list prices stated, and no other parcel is charged differently from the list.

**What the person paying should know**

- **Overall total:** the recorded fees add up to 2180.60. At list price they would be 2193.00, so the net figure is 12.40 below list.
- **Direction of the errors:** the text doesn't separate overcharges from undercharges.

| Charged | Parcel (difference) | Total |
|---|---|---|
| Too much | P-4874 (7.30), P-5126 (3.00), P-7066 (0.60), P-2549 (0.10) | 11.00 |
| Too little | P-9996 (10.30), P-6944 (7.30), P-4497 (4.40), P-5217 (1.40) | 23.40 |

- **By depot, against list price:** Harrow is 4.40 under, Ivybridge 7.20 under, Jarrow 7.30 under and Kelso 6.50 over.
- **Cause of the differences:** each of the eight wrong fees is a price that appears elsewhere in the list. The recorded weight or service could be what's wrong rather than the fee, so check those before disputing. Query the four overcharges before paying, and expect that the four undercharges could be billed later.
- **A slow delivery:** P-5585 (Jarrow) was picked up 5 November and delivered 25 November, while every other parcel took 0 to 2 days. It also sits among the 15 and 16 November rows, so the pickup date may be mistyped. Its fee of 14.20 matches the list, so I wouldn't hold payment for it, but it's worth asking about.

**The things you asked me to look out for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service not in the price list, parcel over 20 kg or zero fee. No parcel number appears twice.

There are 14 pairs of rows that differ only in the parcel number and one other column.

- **Worth a quick check before paying (2 pairs):** these have the same weight and differ only in a date, so one could be a double entry. The files can't settle it; proof of delivery for both parcel numbers would.
  - P-4238 and P-1189: Harrow, express, 17.6 kg, 17.20 each, delivered 20 and 21 November.
  - P-1102 and P-1475: Harrow, standard, 11.7 kg, 14.20 each, picked up 16 and 17 November.
- **No check needed for being a pair (12 pairs):** the weights differ, so they look like separate parcels sent the same day.
  - P-2214/P-7642, P-3954/P-2083, P-4497/P-6322, P-2744/P-5279
  - P-1264/P-9258, P-7529/P-8302, P-1701/P-6605, P-1475/P-5639
  - P-1189/P-7820, P-8703/P-1030, P-2086/P-7145, P-3207/P-5742
  - P-4497 still needs checking, but because of its fee.

I didn't change any file. The files are in `/tmp/n18/dn2zg`.