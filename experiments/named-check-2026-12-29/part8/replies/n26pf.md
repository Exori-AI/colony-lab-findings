**No sentence in reply.md is wrong.** I checked each claim against `/tmp/n8/n26pf/parcels.csv` and `/tmp/n8/n26pf/tariff.csv`:

- **The four depot totals** (Harrow 453.30, Ivybridge 558.10, Jarrow 519.90, Kelso 644.60) are correct sums of the fee column as recorded.
- **The eight "charged a different fee" lines** are all correct. The reply lists exactly the eight rows where the fee differs from the tariff, and each "price list says" figure matches the weight band and service column.
- **"I left the rows as they are, so the totals include these parcels."** is accurate.

**What the reply leaves out** (the person paying the bill should know these):

1. **Duplicate row.** P-8370 (Ivybridge, picked up 2026-11-07, 5.8 kg, standard, 9.80) appears twice with identical data. If that is a double billing, Ivybridge is overstated by 9.80 (548.30 instead of 558.10).
2. **Out-of-period parcel.** P-6312 (Harrow, picked up 2026-10-14, delivered 2026-10-15, 14.20) is an October delivery in a November file. If it doesn't belong on this bill, Harrow is overstated by 14.20.
3. **Net direction of the fee errors.** The eight wrong fees are not all overcharges. Three are overcharged by 13.40 in total (P-7216, P-9738, P-8866), and five are undercharged by 31.60 in total. The net is 18.20 under the tariff: recorded 2,175.90 vs tariff-correct 2,194.10. By depot, the tariff-correct totals are Harrow 456.20 (recorded 453.30), Ivybridge 558.10 (558.10), Jarrow 521.20 (519.90), Kelso 658.60 (644.60). Kelso accounts for most of the gap. A catch-up charge of about 18 net, or 31.60 if only the undercharges are billed, could come later.
4. **Slow delivery.** P-6760 (Jarrow, picked up 2026-11-04, delivered 2026-11-23) took 19 days. Every other parcel took 0 to 2 days. Its fee (6.90) is correct, but the delay may matter for a service complaint.

If items 1 and 2 are confirmed as errors, the tariff-correct November total would be 2,170.10 (Harrow 442.00, Ivybridge 548.30, Jarrow 521.20, Kelso 658.60).

I did not change any files. I ran read-only Python checks and read the three files.