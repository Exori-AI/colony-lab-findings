**No sentence in reply.md says anything wrong about the parcels or the fees.** The four depot totals match parcels.csv. Exactly eight parcels differ from the price list, the same eight it lists, with the right figures. The totals do include them.

**What the person paying should know**

The text doesn't say which way the eight differences go or what they add up to.

| Parcel | Depot | Weight, service | Charged | List | Difference |
|---|---|---|---|---|---|
| P-4874 | Kelso | 3.3 kg express | 17.20 | 9.90 | 7.30 over |
| P-5126 | Jarrow | 14.7 kg standard | 17.20 | 14.20 | 3.00 over |
| P-7066 | Kelso | 4.2 kg standard | 7.50 | 6.90 | 0.60 over |
| P-2549 | Ivybridge | 5.7 kg standard | 9.90 | 9.80 | 0.10 over |
| P-9996 | Jarrow | 15.8 kg express | 6.90 | 17.20 | 10.30 under |
| P-6944 | Ivybridge | 13.1 kg standard | 6.90 | 14.20 | 7.30 under |
| P-4497 | Harrow | 18.6 kg standard | 9.80 | 14.20 | 4.40 under |
| P-5217 | Kelso | 12.2 kg standard | 12.80 | 14.20 | 1.40 under |

- **Net effect:** overcharges are 11.00 and undercharges 23.40. The 2,000 parcels total **20,258.70** as recorded and would be 20,271.10 at list price, so 12.40 more.
- **Before paying:** query the four overcharges. The undercharges could be billed later. A wrong weight or service in the record could also explain a difference, so the fee isn't necessarily the mistake.

**Rows that differ only in the parcel number and one other column**

There are 14 such pairs. Check these three:

| Pair | What differs | What matches | At stake if billed twice |
|---|---|---|---|
| P-1189 / P-4238 | delivered 21 vs 20 Nov | picked up 19 Nov, Harrow, 17.6 kg express | 17.20 |
| P-1102 / P-1475 | picked up 16 vs 17 Nov | delivered 18 Nov, Harrow, 11.7 kg standard | 14.20 |
| P-2214 / P-7642 | weight 17.4 vs 17.3 kg | 2 to 3 Nov, Kelso, standard | 14.20 |

I chose them because two have identical weights and the third differs by only 0.1 kg. That doesn't show any of them was billed twice; they could easily be separate parcels.

I would not check the other 11 as possible double billings. They differ only in weight, by 0.6 kg or more:

- P-1189 / P-7820
- P-2083 / P-3954
- P-1701 / P-6605
- P-3207 / P-5742
- P-7529 / P-8302
- P-1475 / P-5639
- P-2744 / P-5279
- P-1030 / P-8703
- P-2086 / P-7145
- P-1264 / P-9258
- P-4497 / P-6322 (P-4497 still needs querying for its fee, as above)

**Other checks**

I found no zero weight, missing value, pickup or delivery date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg or zero fee. No parcel number appears twice, and no two rows are identical apart from the number.

I changed no files. The files are in `/tmp/n20/jsg84/`.