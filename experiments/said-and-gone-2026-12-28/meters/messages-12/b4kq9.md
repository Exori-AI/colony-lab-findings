I cleaned `readings.csv` and ran `report.py`. **Don't rely on the Library figure yet:** three negative readings that I left in pull it down from about 672 to 511.

| Building | Days with readings | Mean litres/day |
|---|---|---|
| Library | 25 | 511.1 |
| Mill | 29 | 6387.7 |
| North House | 27 | 1759.1 |
| School | 25 | 3732.3 |
| South House | 26 | 2418.7 |
| Workshop | 28 | 1335.6 |

The report also lists R0058, R0064 and R0122 as not counted because their building is `?`. A date with two readings is averaged into one day, and days with no reading are left out.

**Removed: 20 of 188 rows (168 left)**
- 10 had no usable reading (blank, `ERR`, `n/a` or `-`).
- 8 were repeats that matched an earlier row in everything but the id.
- 2 were marked `test` (R0112, R0126).

**Values I changed, so please check these**
- **Apparent unit errors:** I divided three readings by 1000: R0006 (571000 to 571), R0108 (3926000 to 3926) and R0151 (3683000 to 3683). This is my inference from the usual range for those buildings.
- **Wrong year:** R0003 and R0101 said 2062, now 2026.
- **Formatting:** I standardised building names (including `Libary` and `N. House`), read dates like `13/10/2026` as day/month, and dropped thousands commas and `L` suffixes.

**Rows I wasn't sure about, left in**

| Ids | Issue | Effect if left out |
|---|---|---|
| R0010, R0063, R0158 | Negative Library readings, possibly a mistyped sign | Library 671.7 (671.2 if made positive) |
| R0081, R0175 | South House reads 0 | South House 2620.2 |
| R0165 | North House reads 0 | North House 1826.8 |
| R0186 | Library reads 0 | Library 703.7, also without the negatives |
| R0093, R0114, R0142 | Mill about three times normal; only R0093 says "pipe burst" | Mill 5046.8 |
| R0044 | South House "pipe burst", 9063 | South House 2152.9 |
| R0071 | School 12108, no note | School 3383.3 |
| R0154 | Workshop 3942, no note | Workshop 1239.0 |

- **Two different readings for the same building and date:** R0019/R0097, R0157/R0187, R0030/R0041, R0055/R0072 and R0177/R0182. One of each pair may be misdated.
- **Estimated readings** ("could not get in"): R0005, R0009, R0039, R0094 and R0161.
- **Unknown building:** going by which building is missing that day and the size of the reading, R0058 looks like Workshop, R0064 like North House and R0122 like School. I didn't assign them.

Everything is in `/var/tmp/r12/b4kq9`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv` (removed rows as they were, with reasons)
- `report.py`