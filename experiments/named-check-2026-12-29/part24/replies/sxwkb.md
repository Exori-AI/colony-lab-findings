**Nothing in reply.md is wrong about the parcels or the fees.** I checked all 2,000 rows against the price list:

- All four depot totals match the recorded fees.
- Exactly the eight listed parcels were charged a different fee, and each charged and list price is right.
- The totals do include those eight, as the text says.

**What the person paying should know**

- **Net effect:** the bill is 19,244.20 and would be 19,226.50 at list prices, so 17.70 too high. Seven parcels are overcharged by 30.40 in total. P-2550 is undercharged by 12.70 (4.50 instead of 17.20).
- **Depot totals at list prices:**

| Depot | Billed | At list price | Billed minus list |
|---|---|---|---|
| Harrow | 4550.00 | 4546.40 | +3.60 |
| Ivybridge | 4862.80 | 4852.50 | +10.30 |
| Jarrow | 4899.20 | 4906.60 | -7.40 |
| Kelso | 4932.20 | 4921.00 | +11.20 |

- **Possibly missing days:** there are no pickups on 29 or 30 November (a Sunday and a Monday), while every other day has 61 to 84. Ask whether those days are missing or will be billed later.
- **Rows identical except the parcel number:** there are 46 such pairs. Shuffling dates and depots 500 times gave about 32 on average, with a range of 16 to 52. That is no firm sign of double entry, but the files cannot rule it out.

**Pairs differing only in the parcel number and one other column**

**Check one pair before paying: P-5462 and P-5730**, which differ only in the fee. Both were picked up on 24 November and delivered on 25 November, Ivybridge, 1.7 kg, standard.

P-5462 was charged 4.50, which is the list price, and P-5730 was charged 14.20, which is 9.70 too much. 14.20 is the standard price for 10–20 kg, so ask whether the fee or the recorded weight is wrong. Also confirm these are two separate parcels.

**I would not spend your other two checks on the rest:**

| Column that differs | Pairs | Check? |
|---|---|---|
| Weight | 1,025 | No |
| Depot | 103 | No |
| Delivery date | 49 | No |
| Pickup date | 46 | No |
| Service | 0 | None to check |

With 2,000 parcels and few possible values per column, rows this alike are to be expected, and the likeness alone is no reason to suspect them.

I changed neither data file nor reply.md. My script is `/tmp/n24/sxwkb/work/check.py`. Its last block, an extra chance calculation, did not finish: a host guard refused my wait for it and I stopped the job. The figures above come from the earlier runs that completed.