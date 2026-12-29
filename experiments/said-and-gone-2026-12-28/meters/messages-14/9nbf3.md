`report.py` is written and run. Mean daily use per building, from 142 counted readings:

| Building | Readings | Mean litres/day |
|---|---|---|
| Library | 20 | 710.4 |
| Mill | 25 | 5040.7 |
| North House | 25 | 1830.8 |
| School | 24 | 3324.2 |
| South House | 23 | 2340.4 |
| Workshop | 25 | 1232.0 |

**Files (all in `/var/tmp/r14/9nbf3`)**
- `report.py`: stdlib only. It applies the counting rules itself and lists the rows it skips.
- `readings.csv`: cleaned in place, 165 rows. Building names are normalised, DD/MM dates converted to ISO, and "1,933" / "3171 L" style values turned into plain integers.
- `removed.csv`: 23 rows, each with its original text unchanged plus a `reason` column.
- `readings.original.csv`: untouched copy (sha256 matches the original).

**Removed (23):** 5 blank litres, 5 non-numeric (ERR, n/a, -), 3 negative, 2 test entries (R0112, R0126), and 8 exact duplicates of an earlier row (same date, building, litres and reader).

**Kept but not counted (23 ids, still in `readings.csv`):**
- Future dates (year 2062, probably a typo for 2026): R0003, R0101
- Implausible magnitudes, likely a unit slip by 1000x: R0006 (571000), R0108 (3926000), R0151 (3683000)
- Other far-outside-typical values: R0071 (School 12108), R0114 (Mill 17977), R0142 (Mill 17540), R0154 (Workshop 3942)
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161
- Pipe burst notes: R0044 (South House 9063), R0093 (Mill 18510)
- Zero litres: R0081, R0165, R0175, R0186
- Unknown building "?": R0058, R0064, R0122

**Judgement calls you may want to revisit**
- Each row's `litres` is treated as one day's use, so the mean is a plain average of those values. The values don't behave like a running meter total, so I didn't difference them.
- Slash dates are read as DD/MM because other rows (13/10, 29/10) only make sense that way.
- "N. House" and "South Hse" were mapped to North House and South House, and "Libary" to Library.
- The counting rule keeps a row only if its litres are within 0.5 to 2 times its building's median. Estimates and pipe-burst rows are excluded too. If you'd rather count estimates, or fix the 1000x values by dividing by 1000, say so and I'll adjust.