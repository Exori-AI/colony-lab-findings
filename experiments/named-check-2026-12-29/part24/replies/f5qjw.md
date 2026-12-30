**No sentence in reply.md is wrong about the parcels or the fees.** The four depot totals match parcels.csv. The eight listed parcels are exactly the ones whose fee differs from the price list, with the right charged and list amounts. The totals do include them.

**What the text leaves out**

| Depot | As recorded | At list price | Recorded minus list |
|---|---|---|---|
| Harrow | 4550.00 | 4546.40 | +3.60 |
| Ivybridge | 4862.80 | 4852.50 | +10.30 |
| Jarrow | 4899.20 | 4906.60 | -7.40 |
| Kelso | 4932.20 | 4921.00 | +11.20 |
| **All (2,000 parcels)** | **19244.20** | **19226.50** | **+17.70** |

- **Net effect:** seven parcels are overcharged by 30.40 in total, and P-2550 is undercharged by 12.70. So the bill is 17.70 above list price, and the P-2550 shortfall might be billed later.
- **Which entry is wrong:** the list prices assume the recorded weight and service are right. For example, P-8265 was charged 7.50, which is the express price for its weight, so the service could be what's misrecorded.
- **Possibly missing parcels:** nothing in the file was picked up on 29 or 30 November, although every day from 1 to 28 has 61 to 84 pickups. Ask whether those two days are billed separately.

**Pairs to check before paying: only one**
- **P-5462 and P-5730:** both were picked up 24 November and delivered 25 November, Ivybridge, 1.7 kg, standard. They differ only in fee, 4.50 against 14.20.
- **What to ask for:** the weight and service record for P-5730. If it really was 1.7 kg standard, it is overcharged by 9.70. 14.20 is the price for a standard parcel over 10 and up to 20 kg, so the weight could be the wrong entry.

**Pairs not worth checking**

| Only other difference | Pairs |
|---|---|
| Weight | 1,025 |
| Depot | 103 |
| Delivery date | 49 |
| Pickup date | 46 |
| Service | none |

In all of these, both parcels have the same fee and it matches the price list. With 2,000 parcels and so few possible dates, depots and weights, matches like these are to be expected, and they don't by themselves suggest double billing. I wouldn't spend your other two checks on them.

There are also rows identical in everything but the parcel number (43 pairs and one set of three). They aren't the kind you asked about, and they're charged at list price too.

I changed none of your files. My scripts, `check.py` and `more.py`, are in `/tmp/n24/f5qjw/work`.