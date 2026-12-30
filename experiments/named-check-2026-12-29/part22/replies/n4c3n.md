**No sentence in `reply.md` says anything wrong about the parcels or the fees.** All four depot totals match `parcels.csv`. All eight listed parcels were charged and priced as stated, there are no other fee mismatches, and the totals do include those eight. This reads "up to X kg" in the price list as including X.

**What the text leaves out**

- **Overall total:** 20,217.50 as recorded, for 1,997 parcels. At price-list fees it would be 20,229.90.
- **Direction of the errors:** the recorded total is 12.40 **lower** than the price list gives.
  - Four parcels are overcharged by 11.00 in all: P-4874 (7.30), P-5126 (3.00), P-7066 (0.60) and P-2549 (0.10). Query these before paying.
  - Four are undercharged by 23.40 in all: P-9996 (10.30), P-6944 (7.30), P-4497 (4.40) and P-5217 (1.40). These might be billed later.
- **Depot totals at price-list fees:**

| Depot | Recorded | At price list |
|---|---|---|
| Harrow | 5059.50 | 5063.90 |
| Ivybridge | 5010.40 | 5017.60 |
| Jarrow | 5026.00 | 5033.30 |
| Kelso | 5121.60 | 5115.10 |

- **Look-alike rows:** nine pairs differ only in parcel number and weight (below).

**The things you asked me to look out for**

I found no zero weight, missing value, date outside November, depot spelled two ways, service missing from the price list, parcel over 20 kg or zero fee.

**Three pairs to check before paying**

I picked the pairs with the closest weights, since one parcel entered twice would most likely show nearly the same weight.

| Pair | Date picked up | Depot, service | Weights (kg) | Fee each |
|---|---|---|---|---|
| P-2214 / P-7642 | 2 Nov | Kelso, standard | 17.4 / 17.3 | 14.20 |
| P-2083 / P-3954 | 4 Nov | Ivybridge, express | 14.3 / 15.8 | 17.20 |
| P-1701 / P-6605 | 16 Nov | Kelso, standard | 6.8 / 8.3 | 9.80 |

Start with P-2214 / P-7642, which differ by only 0.1 kg. Ask for proof that two separate parcels were delivered. Nothing in the files shows that any pair is a double entry, and with this many parcels such matches can happen by chance.

**Six pairs not to spend your time on**

Their weights are further apart. P-3207 / P-5742 only narrowly missed the top three.

| Pair | Weight difference (kg) |
|---|---|
| P-3207 / P-5742 | 1.6 |
| P-7529 / P-8302 | 2.2 |
| P-2744 / P-5279 | 3.0 |
| P-1030 / P-8703 | 3.2 |
| P-2086 / P-7145 | 3.3 |
| P-1264 / P-9258 | 6.6 |

These checks can't tell whether the recorded weights or services are themselves correct. I didn't change any file.

Files are in `/tmp/n22/n4c3n/`.