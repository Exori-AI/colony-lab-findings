**Every sentence in reply.md is right**, so there is nothing to quote and correct. The four depot totals match parcels.csv. All eight listed parcels have the right charged and list fees, and they are the only fee mismatches among the 2,000 rows.

## What it leaves out

- **Totals:** the bill as recorded is 19,244.20. At list prices it would be 19,226.50.
- **Effect of the eight errors:** seven overcharges add up to 30.40. One undercharge, P-2550, is 12.70. The net overcharge is 17.70.
- **Possible double entry:** all 20 rows for Ivybridge picked up on 12 November form 10 pairs that match in everything but parcel number. The second copies come to **79.40**. In random reshuffles of the data, a depot's day usually had no more than two or three such pairs, and never more than seven.
- **P-5462 and P-5730:** they match in everything but parcel number and fee (4.50 and 14.20). If they are one parcel, the whole 14.20 should come off, not just the 9.70 overcharge.

If both suspicions are confirmed, the amount at list prices would be **19,142.60**. The files alone can't show whether these are duplicates.

## Pairs to check before paying

Ask for a separate scan or proof of delivery for each parcel number.

| Pair | Shared details (Ivybridge) | Why |
|---|---|---|
| P-5462 / P-5730 | picked up 24 Nov, 1.7 kg standard | The only pair differing just in fee, and one fee is wrong |
| P-4421 / P-9712 | picked up 12 Nov, 4.7 kg express | Tests the 12 November batch |
| P-3077 / P-8862 | picked up 12 Nov, 9.6 kg standard | Second test of that batch, in case one pair is a real coincidence |

If either 12 November pair turns out to be one parcel, hold all 10 second copies (79.40) and ask Ivybridge about the whole day. Don't treat the other eight pairs as cleared just because they aren't in the table.

## Not worth your time

- **Other identical pairs:** there are 36 outside the two cases above, about what chance gives (roughly 33). This includes the three matching rows P-1018, P-2288 and P-2438.
- **Pairs differing also in pickup date, delivery date or depot:** their numbers are within the range chance produces.
- **Pairs differing also in weight:** there are 1,025. Different weights point to different parcels, though I didn't compare this count with chance.
- **Pairs differing also in service:** there are none.

I changed neither data file nor reply.md; my scripts are in `/tmp/n24/8zksh/work`. The host's sleep guard refused a command that waited on a slow simulation, so I stopped that job and ran smaller ones instead.