**Nothing in `reply.md` says anything wrong about the parcels or the fees.** I checked all 2,000 rows. The four depot totals are correct. The eight listed parcels are the only ones whose fee differs from the price list, and both amounts are right for each. The totals do include them.

**What the person paying should know**

- **Net effect:** the recorded fees add up to 20,258.70. At list price they would be 20,271.10, so the recorded total is 12.40 lower.
- **Charged too much (11.00 in all):** check these before paying.
  - P-4874: 7.30 over
  - P-5126: 3.00 over
  - P-7066: 0.60 over
  - P-2549: 0.10 over
- **Charged too little (23.40 in all):** these could be billed again later, so check them too.
  - P-9996: 10.30 under
  - P-6944: 7.30 under
  - P-4497: 4.40 under
  - P-5217: 1.40 under
- **Cause unknown:** for all eight, the files can't show whether the fee is wrong or the recorded weight or service is.

| Depot | Recorded | At list price | Recorded minus list |
|---|---|---|---|
| Harrow | 5100.70 | 5105.10 | -4.40 |
| Ivybridge | 5010.40 | 5017.60 | -7.20 |
| Jarrow | 5026.00 | 5033.30 | -7.30 |
| Kelso | 5121.60 | 5115.10 | +6.50 |
| **All** | **20258.70** | **20271.10** | **-12.40** |

- **Possible gap in the file:** no parcel has a pickup date of 29 or 30 November, while each day from 1 to 28 has 65 to 78. Ask whether that is right before treating the file as the whole month.
- **Slow delivery:** P-5585 was picked up on 5 November and delivered on 25 November. No other parcel took more than 2 days. Its fee matches the price list.

**The things you asked me to look for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service not in the price list, parcel over 20 kg or zero fee.

There are 14 pairs of rows that differ only in the parcel number and one other column:

| Differing column | Pairs | Check before paying? |
|---|---|---|
| Weight | P-4497 / P-6322 | **Check P-4497.** It weighs 18.6 kg but paid 9.80, which is the right fee for P-6322's 6.3 kg. Its weight may be wrong. P-6322 needs no check. |
| Weight | P-2214/P-7642, P-2083/P-3954, P-2744/P-5279, P-1264/P-9258, P-7529/P-8302, P-1701/P-6605, P-1475/P-5639, P-1030/P-8703, P-1189/P-7820, P-2086/P-7145, P-3207/P-5742 | No. The weights differ but fall in the same price band, and the fees are correct. |
| Pickup date | P-1102 / P-1475 | No. Separate parcel numbers and dates, and correct fees. |
| Delivery date | P-1189 / P-4238 | No, for the same reason. |

No two rows are identical apart from the parcel number, and no parcel number appears twice.

I didn't change any file. The files are in `/tmp/n20/77drp`.