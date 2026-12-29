I cleaned `readings.csv` and wrote and ran `report.py`. For Library and School, use the second column, because a few suspect rows I left in badly distort the first.

| Building | All rows (L/day) | Rows | Without impossible values (L/day) | Rows |
|---|---|---|---|---|
| Library | 23,328 | 25 | **677** | 21 |
| Mill | 6,388 | 29 | **6,388** | 29 |
| North House | 1,765 | 28 | **1,765** | 28 |
| School | 285,218 | 27 | **3,676** | 25 |
| South House | 2,415 | 27 | **2,415** | 27 |
| Workshop | 1,333 | 29 | **1,333** | 29 |

The second column leaves out negative values and anything of 100,000 L or more. The script also lists R0058, R0064 and R0122 as not counted, because their building is unknown.

**Cleaning**
I removed 20 of 188 rows, leaving 168:
- 10 with no usable reading (blank, `ERR`, `n/a` or `-`)
- 8 repeats with the same date, building, value and reader (I kept the first of each)
- 2 marked "test"

In the rows I kept, I standardised building names and dates, changed the year 2062 to 2026, and removed commas and "L" from values. I read slashed dates as day/month.

**Rows left in for you to check**

| Ids | Concern |
|---|---|
| R0006 (Library), R0108, R0151 (School) | 571,000 to 3,926,000 L; probably entered 1,000 times too large. If so, Library is about 672 and School about 3,690 |
| R0010, R0063, R0158 (Library) | Negative; possibly a mistyped sign |
| R0058, R0064, R0122 | Building `?`; from the gaps on those dates, probably Workshop, North House and School |
| R0081, R0175 (South House), R0165 (North House), R0186 (Library) | Zero use |
| R0093, R0114, R0142 (Mill) | About 17,500 to 18,500 L; only R0093 says "pipe burst". Without all three, Mill is about 5,050 |
| R0044 (South House) | 9,063 L, noted "pipe burst" |
| R0071 (School), R0155 (Workshop) | Far above usual, no note |
| R0005, R0009, R0039, R0094, R0161 | Estimated, not read |
| R0019/R0097, R0157/R0187, R0030/R0041, R0055/R0072, R0177/R0182 | Each pair has the same building and date but different values; one may be misdated |

The means treat each row as one day's use.

Files are in `/var/tmp/r13/pnvmf`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv` (removed rows as they were, with reasons)
- `report.py`