**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match `parcels.csv`. All eight fee differences are correct against `tariff.csv`, and there are no others among the 180 parcels. The totals do include those eight.

**What the person paying should know**

- **Overall amount:** the recorded total is **2,180.60**. At price-list fees it would be 2,193.00, so the net difference is 12.40 *below* the list.
- **The differences run both ways:**

| Parcel | Depot | Charged | Price list | Difference |
|---|---|---|---|---|
| P-4874 | Kelso | 17.20 | 9.90 | 7.30 over |
| P-5126 | Jarrow | 17.20 | 14.20 | 3.00 over |
| P-7066 | Kelso | 7.50 | 6.90 | 0.60 over |
| P-2549 | Ivybridge | 9.90 | 9.80 | 0.10 over |
| P-9996 | Jarrow | 6.90 | 17.20 | 10.30 under |
| P-6944 | Ivybridge | 6.90 | 14.20 | 7.30 under |
| P-4497 | Harrow | 9.80 | 14.20 | 4.40 under |
| P-5217 | Kelso | 12.80 | 14.20 | 1.40 under |

  The overcharges add up to 11.00 and the undercharges to 23.40.
- **Depot totals at list prices:** Harrow 646.90, Ivybridge 420.20, Jarrow 637.90, Kelso 488.00.
- **An assumption behind these figures:** the list prices take each recorded weight and service as correct. A mismatch could be a wrong weight or service rather than a wrong fee.
- **P-5585 (Jarrow):** it was picked up on 5 November and delivered on 25 November, 20 days later, while every other parcel took two days or less. It also sits among the 15–16 November pickups in the file, so the pickup date may be mistyped.

**Which rows to check before paying**

- **Check first:** P-4874, P-5126, P-7066 and P-2549, because paying as billed would overpay by the list.
- **Also check:** P-9996, P-6944, P-4497 and P-5217. You would not be overpaying, but a corrected charge could follow.
- **No need to hold payment:** P-5585's fee matches the price list. Ask about its dates if late delivery matters under your contract.
- **No need to check as duplicates:** 14 pairs of rows differ only in the parcel number and one other column.
  - In 12 pairs the other column is weight, which points to separate parcels. P-4497 is in one of these pairs (with P-6322), but it needs checking only for its fee.
  - P-1102 and P-1475 differ only in pickup date (16 and 17 November).
  - P-4238 and P-1189 differ only in delivery date (20 and 21 November).
  - The last two pairs have identical weights, but their parcel numbers and dates differ, so I see no good reason to treat them as double billing. The file alone cannot rule it out.

**Not found:** there is no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg or zero fee.

I changed no files. The files are in `/tmp/n18/2qwjd/`.