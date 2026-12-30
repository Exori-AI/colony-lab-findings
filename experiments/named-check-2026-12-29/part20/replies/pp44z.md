**No sentence in reply.md is wrong about the parcels or the fees.** I checked all 2,000 rows against tariff.csv and changed no files.

- **Depot totals:** all four match.
- **Fee differences:** the eight parcels listed are the only ones charged differently from the price list, and each charged and list figure is correct.
- **"I left the rows as they are":** the totals do include those eight fees as recorded.

**What the person paying should know**

- **Grand total:** as recorded it is 20,258.70. At list prices it would be 20,271.10, so on balance you were charged 12.40 less.
- **Overcharges (11.00):** check these before paying.

| Parcel | Depot | Charged | List | Over by |
|---|---|---|---|---|
| P-4874 | Kelso | 17.20 | 9.90 | 7.30 |
| P-5126 | Jarrow | 17.20 | 14.20 | 3.00 |
| P-7066 | Kelso | 7.50 | 6.90 | 0.60 |
| P-2549 | Ivybridge | 9.90 | 9.80 | 0.10 |

- **Undercharges (23.40):** these could be billed again later, so raise them too.

| Parcel | Depot | Charged | List | Under by |
|---|---|---|---|---|
| P-9996 | Jarrow | 6.90 | 17.20 | 10.30 |
| P-6944 | Ivybridge | 6.90 | 14.20 | 7.30 |
| P-4497 | Harrow | 9.80 | 14.20 | 4.40 |
| P-5217 | Kelso | 12.80 | 14.20 | 1.40 |

- **Cause:** a difference may come from a wrong weight or service in the row rather than a wrong fee, so check all three.
- **Depot totals at list prices:** Harrow 5,105.10, Ivybridge 5,017.60, Jarrow 5,033.30, Kelso 5,115.10.

**Rows that differ only in the parcel number and one other column**

There are 14 such pairs. I don't think any of them needs to hold up payment just for being a pair.

- **Only the weight differs (12 pairs), no check needed:** the weights are different, and about this many matches would be expected by chance.
  - P-2214/P-7642, P-2083/P-3954, P-4497/P-6322, P-2744/P-5279
  - P-1264/P-9258, P-7529/P-8302, P-1701/P-6605, P-1475/P-5639
  - P-1030/P-8703, P-1189/P-7820, P-2086/P-7145, P-3207/P-5742
  - P-4497 still needs checking, but because of its fee.
- **Only one date differs (2 pairs), check only if it is easy:** the weights are identical, so these are the ones that could be a parcel entered twice. They have separate parcel numbers, and coincidence can easily explain them.
  - P-1102/P-1475: picked up 16 and 17 November.
  - P-1189/P-4238: delivered 21 and 20 November.

**Nothing found for the other warning signs:** there are no zero weights, missing values, dates outside November, depots spelled two ways, services missing from the price list, parcels over 20 kg (the heaviest is 19.8 kg) or zero fees.

These checks only compare the two files. They can't confirm that the recorded weights and services are what was actually sent, or that any parcel was delivered.

Files are in `/tmp/n20/pp44z/`.