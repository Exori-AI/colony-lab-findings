**Nothing in reply.md is wrong about the parcels or the fees.** I checked each sentence against the 2,000 parcels and the price list:

- All four depot totals are correct.
- The eight listed parcels are the only ones charged a fee other than the list price, and each pair of figures is right.
- The totals do include those eight.

## What the text leaves out

- **Possible double charge:** all 20 parcels Ivybridge picked up on 12 November form 10 pairs that differ only in parcel number. This looks like a day entered twice, though the files can't prove it. If it was, you are being charged **79.40** too much.
- **Net effect of the wrong fees:** seven parcels are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70. The net overcharge is **17.70**.
- **Overall total:** it is 19,244.20 as billed and 19,226.50 at list prices. If the 10 pairs are also double entries, it should be 19,147.10.

## Pairs to check before paying

Ask the carrier for pickup or delivery proof that there were two separate parcels:

| Pair | Details (all Ivybridge, picked up 12 November) | Fee each |
|---|---|---|
| P-4421 / P-9712 | 4.7 kg express, delivered 14 November | 9.90 |
| P-3077 / P-8862 | 9.6 kg standard, delivered 13 November | 9.80 |
| P-4959 / P-9064 | 6.7 kg standard, delivered 13 November | 9.80 |

If any of these turns out to be one parcel, query the whole day before paying. The other seven pairs are P-1678/P-8177, P-8880/P-9628, P-6717/P-7701, P-3307/P-9820, P-4083/P-4366, P-2961/P-6760 and P-7785/P-9293.

One point against the double-entry explanation: it would leave only 10 real parcels that day, and Ivybridge's other days have 11 to 30.

## Pairs not worth your checks

- **The other 36 pairs that differ only in parcel number** (three of them come from the trio P-1018, P-2288 and P-2438). About 31 would be expected by chance, so there is no clear sign of double entry.
- **P-5462 / P-5730** differ only in number and fee. P-5730 is already on the wrong-fee list (14.20 instead of 4.50), so dispute that fee. You could ask in the same message whether it is a separate parcel.
- **Pairs that also differ in pickup date, delivery date or depot.** These occur about as often as chance would predict.
- **Pairs that also differ in weight.** These are very common (1,025 pairs), and I did not test them against chance. No pairs differ only in number and service.

The chance figures assume that weight and service don't depend on the day or depot. I changed neither data file nor reply.md; my scripts are in `/tmp/n24/ssbzg/work`. One of them, `chance.py`, was slow and I stopped it before it finished, so none of the figures come from it.