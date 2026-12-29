I cleaned `readings.csv`, taking it from 188 rows to 168, and wrote and ran `report.py`. It says:

| Building | Days with a reading | Mean litres/day |
|---|---|---|
| Library | 22 | 671.7 |
| Mill | 29 | 6387.7 |
| North House | 27 | 1759.1 |
| School | 25 | 3732.3 |
| South House | 26 | 2418.7 |
| Workshop | 28 | 1335.6 |

It also lists what it did not count: R0058, R0064 and R0122 (building unknown), and R0010, R0063 and R0158 (negative litres). Those six rows are still in the file.

**Removed (20 rows, all saved with reasons in `removed.csv`)**
- 10 had no usable litres value (blank, `ERR`, `n/a` or `-`).
- 8 were repeats with the same date, building, litres, reader and note; I kept the first of each.
- 2 were marked "test" (R0112, R0126).

**Values I changed**
- **Check these three:** R0006 (571000 to 571), R0108 (3926000 to 3926) and R0151 (3683000 to 3683). I assumed they were recorded in millilitres, since dividing by 1000 gives normal values for those buildings.
- **Dates:** I read the year 2062 as 2026 (R0003, R0101) and rewrote six day/month/year dates in the same format as the rest.
- **Text:** I standardised building names and removed commas and "L" from litres.

**Rows I left in because I'm not sure they should go**

| Rows | Doubt | Effect on the mean |
|---|---|---|
| R0010, R0063, R0158 | Negative Library values, possibly a sign typo | Counting them as positive gives 671.2 instead of 671.7 |
| R0186 | Zero, Library | 703.7 without it |
| R0165 | Zero, North House | 1826.8 without it |
| R0081, R0175 | Zeros, South House | 2620.2 without them |
| R0093 (marked "pipe burst"), R0114, R0142 (no note) | Very high, Mill | 5046.8 without all three |
| R0071 | 12108, School, no note | 3383.3 without it |
| R0154 | 3942, Workshop, no note | 1239.0 without it |
| R0044 | 9063, South House, "pipe burst" | Counted as real use |

- **Two different readings for one building on one day:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187 and R0177/R0182. All are kept, and the report averages each pair so the day counts once.
- **Unknown building:** judging by missing dates and typical use, R0058 may be Workshop, R0064 North House and R0122 School. I did not assign them.
- **Estimated readings:** R0005, R0009, R0039, R0094 and R0161 are noted as estimated and are counted.

All files are in `/var/tmp/r13/t2kwg`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy of the original)