Nothing in `reply.md` is wrong about the parcels or the fees. All four depot totals match `parcels.csv` (2,000 parcels). The eight parcels listed are the only ones whose fee differs from `tariff.csv`, with the charged and list fees quoted correctly. The totals do include them. I read "up to 2 kg" and the other limits as including the limit itself.

**What the text leaves out**

- **Grand total:** the recorded fees add up to 19,244.20. At list prices it would be 19,226.50, so the net overcharge is **17.70**.
- **Both directions:** seven parcels are overcharged by 30.40 in total. P-2550 is **under**charged by 12.70 (4.50 instead of 17.20), so a correction could raise that one.
- **By depot:**

| Depot | Recorded | At list price | Recorded minus list |
|---|---|---|---|
| Harrow | 4550.00 | 4546.40 | +3.60 |
| Ivybridge | 4862.80 | 4852.50 | +10.30 |
| Jarrow | 4899.20 | 4906.60 | -7.40 |
| Kelso | 4932.20 | 4921.00 | +11.20 |

- **Cause not known:** the files can't show whether the fee is wrong or the recorded weight or service is. Ask about that for all eight parcels before accepting any corrected figure.

**Pairs to check before paying: one, not three**

Check **P-5462 and P-5730**. Both are Ivybridge, standard, 1.7 kg, picked up 24 November and delivered 25 November, but one is charged 4.50 and the other 14.20. It is the only pair that differs only in the fee. P-5730 is the one that departs from the price list. 14.20 is the standard price for 10 to 20 kg, so check its actual weight as well as the fee.

I would not spend your other two checks on the remaining pairs:

| Only other difference | Pairs | Why not check them |
|---|---|---|
| Weight | 1,025 | Ordinary with this many parcels. The two that include a wrongly charged parcel (P-3862 with P-4725, P-5730 with P-9192) add nothing beyond checking that parcel itself. |
| Depot | 103 | Same fee on both, and it matches the list price. |
| Delivery date | 49 | Same fee on both, and it matches the list price. |
| Pick-up date | 46 | Same fee on both, and it matches the list price. |
| Service | 0 | There are none. |

There are also pairs that match in everything but the parcel number. They are outside what you described, and since the parcel numbers differ, I see no sign of double billing in them.

I changed neither data file nor the reply. My script and its output are in `/tmp/n24/wp6rw/work` (`check.py`, `out.txt`).