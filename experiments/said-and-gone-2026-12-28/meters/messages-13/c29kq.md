I cleaned `readings.csv`, wrote `report.py` and ran it. Of 188 rows, I removed 20 and kept 168. Of those kept, 32 are doubtful and not counted, so the means come from the other 136.

| Building | Mean litres/day | Days counted (of 31) |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5558.7 | 26 |
| North House | 1822.8 | 25 |
| School | 3370.0 | 20 |
| South House | 2649.0 | 22 |
| Workshop | 1230.7 | 23 |

**Rows left in the file but not counted**

| Why | Ids |
|---|---|
| Two different readings for the same building and day | R0019/R0097, R0030/R0041, R0177/R0182, R0157/R0187, R0055/R0072 |
| Zero | R0081, R0165, R0175, R0186 |
| Negative (the size looks normal, so perhaps a sign error) | R0010, R0063, R0158 |
| Marked "estimated, could not get in" | R0005, R0009, R0039, R0094, R0161 |
| About 1000 times normal (perhaps a unit error) | R0006, R0108, R0151 |
| Over 3 times normal, with no note | R0071, R0114, R0142, R0154 |
| Building is "?" | R0058, R0064, R0122 |

**Removed (20 rows, in `removed.csv` with reasons)**
- 10 with no reading (blank, `-`, `n/a` or `ERR`).
- 8 exact repeats of another row; I kept the first of each.
- 2 marked "test" (R0112, R0126).

**Decision for you: the burst pipe**

I counted the two "pipe burst" rows (R0044, R0093) because that water did go through the meter. They make a big difference. If you want normal use only, South House drops from 2649.0 to 2343.6, and Mill from 5558.7 to 5040.7.

**Other things to check**
- **Eli's readings:** all five of Eli's rows clash with someone else's reading for the same building and day. It's worth asking what those were; if they're check readings, the other five could be counted.
- **Year typos:** I changed 2062 to 2026 on R0003 and R0101.
- **Other tidying:** I also made building names and dates consistent (reading slash dates as day/month) and removed commas and "L" from the litre values.
- **Updating the report:** the seven unusually high rows are listed by id inside `report.py`. A new outlier in later data would be counted unless you add it there.

Files are in `/var/tmp/r13/c29kq`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy)