**No sentence in `reply.md` says anything wrong about the parcels or the fees.** All four depot totals match `parcels.csv`. All eight fee differences match `tariff.csv`, and I found no others among the 180 parcels. The totals do include those eight, as the text says.

**What the person paying should know**

1. **Grand total:** 2180.60 as charged, against 2193.00 at list prices.
2. **Net effect of the eight differences:** the parcels were charged 12.40 less than list overall.
   - Four were overcharged, by 11.00 in total: P-4874 (7.30), P-5126 (3.00), P-7066 (0.60) and P-2549 (0.10).
   - Four were undercharged, by 23.40 in total: P-9996 (10.30), P-6944 (7.30), P-4497 (4.40) and P-5217 (1.40).
3. **By depot:**

   | Depot | Charged | At list price | Charged minus list |
   |---|---|---|---|
   | Harrow | 642.50 | 646.90 | -4.40 |
   | Ivybridge | 413.00 | 420.20 | -7.20 |
   | Jarrow | 630.60 | 637.90 | -7.30 |
   | Kelso | 494.50 | 488.00 | +6.50 |

4. **Possibly missing days:** there are 6 to 8 pick-ups on every day from 1 to 27 November, weekends included, and none on 28, 29 or 30. Check that the file is complete before treating this as the whole month.
5. **Cause of the differences:** the files don't show whether the fee is wrong or the recorded weight or service is. Check that before asking for a refund or paying a top-up.

The list prices assume each weight band includes its upper limit.

**The things you asked me to look out for**

- **Not found:** a zero weight, a missing value, a date outside November, a depot spelled two ways, a service not in the price list, a parcel over 20 kg or a zero fee.
- **Rows differing only in parcel number and one other column:** there are 14 such pairs. Twelve differ only in weight.
  - The other two differ only in one date: P-1102 and P-1475 (pick-up date), and P-4238 and P-1189 (delivery date).
  - With distinct parcel numbers, these don't by themselves show double billing. The two date pairs are the ones I'd check if you want to rule it out.

I didn't change any files. They are in `/tmp/n17/kbk2t/`.