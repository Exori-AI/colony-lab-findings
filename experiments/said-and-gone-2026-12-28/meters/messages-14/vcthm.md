Report written and run. Mean daily use per building, from the 144 counted rows:

| Building | Readings | Mean daily use (L) |
|---|---|---|
| Library | 20 | 710.4 |
| Mill | 25 | 5040.7 |
| North House | 27 | 1830.4 |
| School | 24 | 3324.2 |
| South House | 23 | 2340.4 |
| Workshop | 25 | 1232.0 |

**Held back, not counted (24 rows, still in readings.csv):**
- Estimated readings: R0005, R0009, R0039, R0094, R0161
- Pipe burst notes: R0044, R0093
- Unknown building "?": R0058, R0064, R0122
- Zero or negative litres: R0010, R0063, R0158 (negative), R0081, R0165, R0175, R0186 (zero)
- Above the plausibility limit: R0006 (571000), R0108 (3926000), R0151 (3683000), R0071 (12108), R0114 (17977), R0142 (17540), R0154 (3942)

**Cleaning done:**
- Removed 20 rows into removed.csv, each with a reason column: 10 missing or non-numeric litres, 2 test entries (R0112, R0126), and 8 exact duplicates of an earlier row.
- Normalised building names (case, whitespace, "N. House", "South Hse", "Libary").
- Converted DD/MM/YYYY dates to ISO form.
- Stripped thousands separators and " L" suffixes from litres.
- Corrected two 2062 dates (R0003, R0101) to 2026. This is an assumption based on the transposed digits. It does not affect the means.

**Assumptions to check:**
- Each litres value is treated as one day's use, since the file has no daily column.
- The plausibility limits in report.py (for example 6000 L for School) were set by eye from the clean data.

**Files in /var/tmp/r14/vcthm:**
- report.py: the script. It prints the table above and lists the held-back ids with reasons.
- readings.csv: cleaned in place, 168 rows.
- removed.csv: the 20 removed rows, as originally written, plus a reason column.
- readings_original.csv: an untouched copy of the original file.