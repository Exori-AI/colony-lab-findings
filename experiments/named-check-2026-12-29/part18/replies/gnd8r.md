**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match parcels.csv. The eight listed parcels have the right charged and list prices, and they are the only mismatches among the 180 rows. The totals do include them.

**What the person paying should know**

- **Overall:** the recorded total is **2,180.60**. At list price it would be **2,193.00**, so the net figure is 12.40 under.
- **Overcharges, 11.00 in all (query these before paying):**
  - P-4874: 7.30
  - P-5126: 3.00
  - P-7066: 0.60
  - P-2549: 0.10
- **Undercharges, 23.40 in all (these might be billed later):**
  - P-9996: 10.30
  - P-6944: 7.30
  - P-4497: 4.40
  - P-5217: 1.40
- **Cause of the mismatches:** the files don't show whether the fee, weight or service is wrong. For example, P-5126 is recorded as standard, but its 17.20 is the express price for its weight.
- **By depot, recorded against list price:**

| Depot | Recorded | At list price |
|---|---|---|
| Harrow | 642.50 | 646.90 |
| Ivybridge | 413.00 | 420.20 |
| Jarrow | 630.60 | 637.90 |
| Kelso | 494.50 | 488.00 |

- **P-5585 (Jarrow):** it shows pickup on 5 November and delivery on 25 November, 20 days later, when every other parcel took two days at most. The row sits between pickups of 15 and 16 November, so the pickup date may be mistyped. Its fee of 14.20 matches the price list, but confirm the delivery.

**Rows that differ only in the parcel number and one other column**

*Worth checking before paying.* These two pairs have the same depot, weight, service and fee, and differ in one date. They could be one parcel entered twice, though nothing else suggests it and it may well be coincidence.

| Pair | Difference | Fee each |
|---|---|---|
| P-1102 / P-1475 (Harrow, 11.7 kg) | picked up 16 vs 17 November | 14.20 |
| P-4238 / P-1189 (Harrow, 17.6 kg) | delivered 20 vs 21 November | 17.20 |

*No need to check as duplicates.* These 12 pairs differ in weight, so they look like separate parcels:

- P-2214 / P-7642
- P-3954 / P-2083
- P-4497 / P-6322
- P-2744 / P-5279
- P-1264 / P-9258
- P-7529 / P-8302
- P-1701 / P-6605
- P-1475 / P-5639
- P-1189 / P-7820
- P-8703 / P-1030
- P-2086 / P-7145
- P-3207 / P-5742

P-4497 still needs checking for its fee, and P-1475 and P-1189 for the date pairs above.

**The other things you asked me to look for** did not turn up. There is no zero weight, missing value, date outside November, depot spelled two ways, unlisted service, parcel over 20 kg or zero fee.

I didn't change any file. The files are in `/tmp/n18/gnd8r/`.