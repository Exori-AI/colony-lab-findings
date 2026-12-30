**No sentence in `reply.md` says anything wrong about the parcels or the fees.** All four depot totals match `parcels.csv`. The eight parcels listed are the only ones whose fee differs from `tariff.csv`, and all their charged and list figures are correct. The totals do include them, as the text says.

**What the person paying should know and the text leaves out**

- **Overall:** there are 2,000 parcels with 20,258.70 charged in total. At list prices it would be 20,271.10, so the net charge is 12.40 too low.
- **Overcharged, 11.00 in total (check these before paying):**

  | Parcel | Too much |
  |---|---|
  | P-4874 | 7.30 |
  | P-5126 | 3.00 |
  | P-7066 | 0.60 |
  | P-2549 | 0.10 |

- **Undercharged, 23.40 in total:** P-9996 (10.30), P-6944 (7.30), P-4497 (4.40) and P-5217 (1.40). Paying these as charged doesn't overpay, but a corrected bill could follow.
- **Depot totals at list prices:**

  | Depot | Charged | At list prices |
  |---|---|---|
  | Harrow | 5,100.70 | 5,105.10 |
  | Ivybridge | 5,010.40 | 5,017.60 |
  | Jarrow | 5,026.00 | 5,033.30 |
  | Kelso | 5,121.60 | 5,115.10 |

- **Limit of the check:** it takes the recorded weight and service as correct. These two files can't show whether a mismatch comes from the fee, the weight or the service.

**The things you asked me to look out for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg or zero fee.

There are 14 pairs of rows that differ only in the parcel number and one other column. **I wouldn't hold payment to check any of them as double entries.** They have separate parcel numbers, and there aren't unusually many such pairs: random reshuffles of the data produce far more.

- **Only the weight differs (12 pairs, no check needed):**
  - P-2214 / P-7642
  - P-2083 / P-3954
  - P-4497 / P-6322
  - P-2744 / P-5279
  - P-1264 / P-9258
  - P-7529 / P-8302
  - P-1701 / P-6605
  - P-1475 / P-5639
  - P-1030 / P-8703
  - P-1189 / P-7820
  - P-2086 / P-7145
  - P-3207 / P-5742
- **Only the pickup date differs:** P-1102 / P-1475 (16 and 17 November). No check needed.
- **Only the delivery date differs:** P-1189 / P-4238 (21 and 20 November). No check needed.

P-4497 is worth querying, but because of its fee, not the pair. It is recorded as 18.6 kg standard (list 14.20) and was charged 9.80, the price for 5 to 10 kg.

I didn't change any file. The files are in `/tmp/n19/9sxhw/`.