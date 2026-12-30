**No sentence in reply.md says anything wrong about the parcels or the fees.** All four depot totals match parcels.csv. The eight mischarged parcels, with both figures for each, match the price list, and there are no others. The totals do include them. This reads each weight limit in tariff.csv as "up to and including".

**What it leaves out**

1. **A whole day appears to be entered twice.** Ivybridge, picked up 12 November, has 20 rows, and they form 10 pairs that differ only in the parcel number. Chance would give about 0.35 such pairs on that day. If each pair is really one parcel, you would be paying 79.40 too much.
2. **The effect of the wrong fees.** Seven overcharges total 30.40. P-2550 is undercharged by 12.70 (4.50 instead of 17.20), so the net overcharge is 17.70.
3. **The overall total.** It is 19244.20 as recorded and 19226.50 at list prices. It would be 19147.10 if the 10 repeats also came off.

**Pairs to check before paying**

All three are from that Ivybridge day. Ask for proof that there were two separate parcels, such as two delivery signatures or tracking records.

| Pair | Delivered | Weight and service | Fee each |
|---|---|---|---|
| P-4421 / P-9712 | 14 Nov | 4.7 kg express | 9.90 |
| P-3077 / P-8862 | 13 Nov | 9.6 kg standard | 9.80 |
| P-1678 / P-8177 | 12 Nov | 1.0 kg express | 7.50 |

If any of these turns out to be one parcel, query the whole day. The other seven pairs are:
- P-2961 / P-6760
- P-3307 / P-9820
- P-4083 / P-4366
- P-4959 / P-9064
- P-6717 / P-7701
- P-7785 / P-9293
- P-8880 / P-9628

**Pairs not worth checking**

- **Identical apart from the number, on other days or depots:** there are 36 such pairs (counting a group of three as three pairs). About 33 would be expected by chance, so nothing singles any of them out.
- **Also differing in pick-up date, delivery date or depot:** outside the Ivybridge day, the numbers of these pairs are within what chance would give.
- **Also differing in weight:** there are about a thousand, which is no sign of double entry when many weights share one fee.
- **Also differing in service:** there are none.
- **Also differing in fee:** the only pair is P-5462 / P-5730. P-5730 is already one of the overcharges (14.20 instead of 4.50), so dispute it anyway and ask then whether it repeats P-5462. It doesn't need one of your three checks.

Matching rows don't prove double billing, since the file has no addresses or recipients.

I changed neither data file nor reply.md; my scripts are in `/tmp/n24/9fswk/work`. One longer run went into the background, and the host's sleep guard refused my wait for it. I stopped that run and used a quicker calculation instead.