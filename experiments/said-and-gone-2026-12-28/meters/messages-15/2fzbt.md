The report is written and run. Mean daily use per building, from 134 counted rows:

| Building | Mean (litres) | Rows |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1822.8 | 25 |
| School | 3370.0 | 20 |
| South House | 2343.6 | 21 |
| Workshop | 1230.7 | 23 |

I treated each `litres` value as one day's use, because the values don't rise steadily like cumulative meter readings would.

**Files in /var/tmp/r15/2fzbt**
- `readings_original.csv`: untouched copy of the original (188 rows).
- `readings.csv`: cleaned in place, 165 rows. Building names are normalised (for example "N. House", "Libary", "mill"), dates are ISO (6 `DD/MM/YYYY` dates converted), and litres are plain integers (`1,933`, `3171 L` fixed).
- `removed.csv`: 23 removed rows, exactly as they were, with a `removal_reason` column.
- `report.py`: standard library only. It skips held ids and any row that fails basic checks.

**Removed (23):** 8 exact duplicates (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188, each of an earlier row), 2 test entries (R0112, R0126), 10 with no usable value (blank, ERR, n/a, `-`), 3 negative (R0010, R0063, R0158).

**Held (31): in readings.csv, not counted.** Please decide on these:
- Contradicting readings for the same building on the same day, both rows of each pair held: R0019/R0097 (North House, 10-05), R0157/R0187 (South House, 10-07), R0030/R0041 (School, 10-11), R0055/R0072 (Workshop, 10-19), R0177/R0182 (School, 10-23).
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161.
- Unknown building "?": R0058, R0064, R0122.
- Zero for a whole building on a day: R0081, R0165, R0175, R0186.
- About 1000x the usual value, possibly a unit error: R0006, R0108, R0151.
- Pipe burst or far above normal use: R0044, R0093 (noted as pipe bursts), and R0071, R0114, R0142, R0154 (no note).

**Other findings**
- Every one of Eli's five readings (R0041, R0055, R0097, R0177, R0187) is in a contradicting pair. Worth checking with Eli.
- R0003 and R0101 have dates in 2062, probably 2026. I left them unchanged and counted them, since the date doesn't affect the mean.
- Duplicates are judged on identical date, building, litres, and reader.