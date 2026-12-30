No sentence in reply.md says anything wrong about the parcels or the fees. All four depot totals match parcels.csv. The eight listed parcels are exactly the ones whose fee differs from the price list, with the right amounts. The totals do include them. This assumes "up to" a weight includes that exact weight.

**What the text leaves out that the payer should know**

- **Money at stake:** the eight wrong fees net to 12.40 less than list price, but they go both ways.

| Overcharged, dispute these | By | Undercharged, may be billed later | By |
|---|---|---|---|
| P-4874 | 7.30 | P-9996 | 10.30 |
| P-5126 | 3.00 | P-6944 | 7.30 |
| P-7066 | 0.60 | P-4497 | 4.40 |
| P-2549 | 0.10 | P-5217 | 1.40 |
| **Total** | **11.00** | **Total** | **23.40** |

- **Overall total:** it is 20,217.50 as charged for 1,997 parcels, and would be 20,229.90 at list prices.
- **Possibly missing parcels:** nothing was picked up on 29 or 30 November, although every day from the 1st to the 28th has 65 to 78 pickups. There are also no late-October pickups delivered in early November. Ask whether those are billed separately or later.
- **One odd date:** P-5585 (Jarrow) was picked up on 5 November and delivered on the 25th. Every other parcel took 0 to 2 days. Its fee of 14.20 matches the price list, but a date may be wrong.

**Pairs that differ only in parcel number and one other column**

There are nine such pairs, all differing only in weight. **Check just one, P-2214 and P-7642.** Both are Kelso standard, picked up 2 November, delivered 3 November, and charged 14.20, at 17.4 kg and 17.3 kg. A 0.1 kg gap could be one parcel weighed and entered twice. It could just as easily be two similar parcels, so this is a precaution, not a likely error.

I would not check the other eight, whose weights are 1.5 to 6.6 kg apart and so look like separate parcels:

- P-2083 and P-3954
- P-2744 and P-5279
- P-1264 and P-9258
- P-7529 and P-8302
- P-1701 and P-6605
- P-1030 and P-8703
- P-2086 and P-7145
- P-3207 and P-5742

**Other things you asked me to look for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg (the heaviest is 19.8 kg) or zero fee. No parcel number is repeated, and no two rows are identical apart from the number.

I changed no files. Everything is in `/tmp/n22/t2rwt`.