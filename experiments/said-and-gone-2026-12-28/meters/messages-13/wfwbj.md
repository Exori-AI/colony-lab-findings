I cleaned `readings.csv`, wrote `report.py` and ran it. These are the mean daily figures for October 2026:

| Building | Days counted (of 31) | Mean litres/day |
|---|---|---|
| Library | 20 | 710.4 |
| Mill | 26 | 5558.7 |
| North House | 25 | 1822.8 |
| School | 20 | 3370.0 |
| South House | 22 | 2649.0 |
| Workshop | 23 | 1230.7 |

**Removed (20 of 188 rows, saved to `removed.csv` with reasons)**
- **No reading (10):** litres was blank, `ERR`, `n/a` or `-`.
- **Exact duplicates (8):** everything matched except the ID, so I kept the first of each pair.
- **Test entries (2):** R0112 and R0126, both 123 litres and noted "test".

**Fixed in place:** I standardised building names, `DD/MM/YYYY` dates and litre values such as `1,933` or `3171 L`. I also changed the year 2062 to 2026 in two rows.

**Left in the file but not counted (32 rows), for you to check**

| Why | IDs | What might be going on |
|---|---|---|
| Two different readings for one building and day | R0019/R0097, R0030/R0041, R0177/R0182, R0157/R0187, R0055/R0072 | Each pair has one reading by Eli; I can't tell which is right |
| Building is `?` | R0058, R0064, R0122 | Probably Workshop, North House and School, judging by size and missing days |
| Negative litres | R0010, R0063, R0158 | Possibly a stray minus sign |
| Zero litres | R0081, R0165, R0175, R0186 | Could be no use, or a failed reading |
| Noted as estimated | R0005, R0009, R0039, R0094, R0161 | The meter wasn't read |
| About 1000 times normal | R0006, R0108, R0151 | Possibly millilitres, meaning 571, 3926 and 3683 litres |
| About 3 times normal or more, no note | R0071, R0114, R0142, R0154 | Could be a leak or a misread |

**One choice to confirm:** I counted the two "pipe burst" readings (R0044 and R0093) because that water was recorded as used. If you want typical daily use instead, leaving them out changes two figures:
- **Mill:** 5040.7 instead of 5558.7.
- **South House:** 2343.6 instead of 2649.0.

The list of uncounted IDs is written into `report.py`. When you've checked a row, correct it in `readings.csv` if needed and delete its ID from that list.

Everything is in `/var/tmp/r13/wfwbj`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy)