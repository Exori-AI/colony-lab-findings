**Nothing in reply.md is wrong.** The four depot totals match parcels.csv. All eight listed parcels have the charged fee and list price stated, and there are no other fee mismatches. The totals do include those eight.

**What the person paying should know**
- **Net effect of the fee errors:** the bill is 19244.20 as recorded and 19226.50 at list prices, so 17.70 too high. Seven parcels are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70.
- **Depot totals at list prices:**

| Depot | At list prices | Change from recorded |
|---|---|---|
| Harrow | 4546.40 | -3.60 |
| Ivybridge | 4852.50 | -10.30 |
| Jarrow | 4906.60 | +7.40 |
| Kelso | 4921.00 | -11.20 |

- **Possible double billing:** all 20 Ivybridge parcels picked up on 12 November form 10 pairs that differ only in parcel number. This looks like a day entered twice. If so, another **79.40** is overcharged, and the correct total would be 19147.10.

**The three pairs to check before paying**

All three are from that day. Their weight or service is relatively uncommon, so a coincidental match is less likely.

| Pair | Weight and service | Fee each |
|---|---|---|
| P-4421 / P-9712 | 4.7 kg express | 9.90 |
| P-3077 / P-8862 | 9.6 kg standard | 9.80 |
| P-4959 / P-9064 | 6.7 kg standard | 9.80 |

Ask the carrier for proof that two separate parcels were collected and delivered, such as addresses or scans. If these turn out to be doubles, dispute the other seven pairs too:
- P-8880 / P-9628
- P-6717 / P-7701
- P-1678 / P-8177
- P-3307 / P-9820
- P-4083 / P-4366
- P-2961 / P-6760
- P-7785 / P-9293

**Pairs not worth your time**
- **Other pairs differing only in parcel number:** there are 36, including the three combinations among P-1018, P-2288 and P-2438. Chance alone would give about 32 (usual range 21 to 43), so matching rows are no sign of an error there.
- **Pairs also differing in pickup date, delivery date or depot:** their numbers are about what chance would give, once 12 November at Ivybridge is set aside.
- **Pairs also differing in weight:** there are very many, as expected when a whole weight band has one price.
- **Pairs also differing in service:** there are none.
- **P-5462 / P-5730 (differ only in fee):** this needs no separate check, because P-5730 is already one of the wrong fees (14.20 instead of 4.50). When you dispute it, ask whether it also repeats P-5462.

The chance figures come from shuffling weights among parcels with the same service 200 times, so they are estimates. The files alone cannot prove that any pair is a double.

I changed neither data file nor reply.md; my scripts are in `/tmp/n24/w3mnf/work`. A first, longer simulation ran in the background, and the host's sleep guard refused my wait for it. I stopped it and ran the smaller one directly.