**Nothing in reply.md is wrong about the parcels or the fees.** All four depot totals match parcels.csv. All eight listed fees are right, both charged and list price, and no other row differs from tariff.csv. The totals do include those eight.

**What it leaves out**

1. **Possible double billing.** All 20 rows for Ivybridge picked up on 12 November form 10 pairs that differ only in parcel number. Chance would give about 0.4 such pairs for that depot and day. If each pair is really one parcel, the overcharge is **79.40**. The data alone can't prove that.
2. **The effect of the wrong fees.** Seven parcels are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70, so the net overcharge is **17.70**. Expect that the carrier may rebill P-2550.
3. **The overall total.** It is 19,244.20 as recorded and 19,226.50 at list prices. If the 10 suspected duplicates are also confirmed, it would be 19,147.10.

| Depot | Recorded | At list price |
|---|---|---|
| Harrow | 4550.00 | 4546.40 |
| Ivybridge | 4862.80 | 4852.50 |
| Jarrow | 4899.20 | 4906.60 |
| Kelso | 4932.20 | 4921.00 |

**Check these three pairs before paying** (all Ivybridge, 12 November)

| Pair | Weight, service | Fee each |
|---|---|---|
| P-4421 / P-9712 | 4.7 kg, express | 9.90 |
| P-3077 / P-8862 | 9.6 kg, standard | 9.80 |
| P-4959 / P-9064 | 6.7 kg, standard | 9.80 |

Ask the carrier or depot for proof of two separate parcels, such as two scans or signatures. If these turn out to be single parcels, dispute all ten pairs. The other seven are:
- P-1678 / P-8177
- P-2961 / P-6760
- P-3307 / P-9820
- P-4083 / P-4366
- P-6717 / P-7701
- P-7785 / P-9293
- P-8880 / P-9628

**Not worth checking as duplicates**
- **The other 36 identical pairs:** light parcels often match by chance. I shuffled weights among parcels of the same service (200 runs), which gave about 33 identical pairs for the whole month. There are 46, or 36 without the Ivybridge day.
- **The three identical rows P-1018 / P-2288 / P-2438:** a group of three turned up by chance in 42% of those runs.
- **Pairs that also differ in pickup date, delivery date or depot:** there are about as many as chance would give.
- **Pairs that also differ in weight:** there are over a thousand, and a different weight is no sign of a double entry. I didn't test these against chance.
- **P-5462 / P-5730 (differ only in fee):** dispute P-5730's fee, which is already in the list of eight (14.20 instead of 4.50). The match itself is no real sign of a duplicate.

I changed neither data file nor reply.md. My scripts are in /tmp/n24/dcw5c/work.