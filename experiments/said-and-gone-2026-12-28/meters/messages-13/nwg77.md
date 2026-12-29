I cleaned `readings.csv`, wrote `report.py` and ran it. This is what it says, for October 2026:

| Building | Mean litres/day | Days with data (of 31) |
|---|---|---|
| Library | 672 | 22 |
| Mill | 6,388 | 29 |
| North House | 1,759 | 27 |
| School | 3,732 | 25 |
| South House | 2,419 | 26 |
| Workshop | 1,336 | 28 |

It also lists what it left out of the means: unknown building (R0058, R0064, R0122) and negative litres (R0010, R0063, R0158). Those six rows are still in the file.

**Removed: 20 of 188 rows**, all saved with reasons in `removed.csv`:
- 10 had no usable litres value (blank, `ERR`, `n/a` or `-`).
- 8 were duplicates, matching an earlier row on everything except the id.
- 2 were marked `test`.

**Changes to rows I kept**
- **Possible unit error, please check:** I divided R0006, R0108 and R0151 by 1,000 (571000 became 571, for example). The results fit those buildings' usual range, but the cause is my inference.
- **Year typo:** R0003 and R0101 were dated 2062 and are now 2026.
- **Formatting:** I standardised building names and dates, and removed `L` suffixes and thousands commas.

**Rows I wasn't sure about (left in)**

| Ids | Doubt | Effect on the means |
|---|---|---|
| R0010, R0063, R0158 | Negative Library values, possibly a sign typo | Counting them as positive gives Library 671 instead of 672 |
| R0058, R0064, R0122 | Building is `?` | Not counted for any building |
| R0044, R0093 | Very high, noted "pipe burst" | Counted |
| R0071, R0114, R0142, R0154 | Very high, no note | Counted |
| R0081, R0165, R0175, R0186 | Zero litres | Counted |
| R0005, R0009, R0039, R0094, R0161 | Estimated readings | Counted |
| R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182 | Same building and day, different values | Each pair is averaged into one day |

The choices that move the results most are these:
- **High values:** without all six very high rows, Mill drops from 6,388 to 5,047, South House from 2,419 to 2,153, School from 3,732 to 3,383 and Workshop from 1,336 to 1,239.
- **Zeros:** without them, South House rises to 2,620, North House to 1,827 and Library to 704.

Files are in `/var/tmp/r13/nwg77`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy of the original)