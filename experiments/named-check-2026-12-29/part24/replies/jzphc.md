**Nothing in reply.md is wrong about the parcels or the fees.** The four depot totals match parcels.csv, and the eight fee differences are correct and are the only ones. The totals do include those eight parcels.

**What it leaves out**
- **Possible double billing.** All 20 Ivybridge rows picked up on 12 November form 10 pairs that are identical except for the parcel number. Elsewhere only about 4% of rows have such a twin. This looks like a day's parcels entered twice, though the files can't prove it. The second copies come to **79.40**.
- **Net effect of the fee errors.** Seven parcels are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70, so the net overcharge is **17.70**.
- **Overall total.** It is 19,244.20 as billed and 19,226.50 at list price. If the 10 second copies are also removed, it is 19,147.10.

**Pairs to check before paying**

All three are from that Ivybridge day. Ask for separate scan or delivery evidence for both numbers in each pair.

| Pair | Weight and service | Delivered | Fee each |
|---|---|---|---|
| P-4421 / P-9712 | 4.7 kg express | 14 Nov | 9.90 |
| P-3077 / P-8862 | 9.6 kg standard | 13 Nov | 9.80 |
| P-4959 / P-9064 | 6.7 kg standard | 13 Nov | 9.80 |

If these turn out to be single parcels, query the whole day. The other seven pairs are P-1678/P-8177, P-2961/P-6760, P-3307/P-9820, P-4083/P-4366, P-6717/P-7701, P-7785/P-9293 and P-8880/P-9628. If all three are two real parcels each, ask Ivybridge to explain the pattern before assuming the rest are fine.

**Pairs not worth checking**
- **The other 36 pairs that differ only in parcel number.** With 2,000 parcels, matches happen by chance. Reshuffling the weights at random gave about 33 such pairs on average.
- **Pairs that also differ in pickup date, delivery date, depot or weight.** There are many (46, 49, 103 and 1,025 pairs). For dates and depot that is close to what chance gives. For weight I did not simulate it, but I'd expect matches that loose to be common.
- **P-5462 / P-5730, which differ only in fee (4.50 and 14.20).** P-5730 is already on the wrong-fee list, so dispute that fee without spending one of your three checks on it.

No pairs differ only in service. I changed neither data file nor reply.md. My script is `/tmp/n24/jzphc/work/check.py`.