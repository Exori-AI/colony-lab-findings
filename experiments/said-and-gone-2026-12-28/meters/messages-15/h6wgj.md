The report is written and run. Mean daily use by building, from 142 counted readings:

| Building | Mean (L/day) | Readings counted |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1830.8 | 25 |
| School | 3324.2 | 24 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

I treated each row's litres value as that day's use. The values don't rise over time, so they aren't cumulative meter readings, and the mean is taken over rows.

**Cleaning (in place):** 162 rows kept, 26 removed. Original is at `/var/tmp/r15/h6wgj/readings_original.csv` (read-only). Removed rows, with reasons, are in `removed.csv`.
- Removed (26): 5 blank litres (R0014, R0056, R0084, R0120, R0145); 5 non-numeric (R0059, R0083, R0118, R0140, R0179); 3 negative (R0010, R0063, R0158); 3 with building "?" (R0058, R0064, R0122); 2 test entries (R0112, R0126); 8 duplicates of an earlier row (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188).
- Fixed in place: building name variants (e.g. "mill", "Mill ", "N. House", "South Hse", "Libary"); DD/MM/YYYY dates (R0027, R0038, R0105, R0109, R0132, R0147); thousands separators and " L" suffixes.

**Uncertain rows, kept in `readings.csv` and not counted (20 ids):**
- Date in 2062, probably a typo for 2026: R0003, R0101
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161
- Pipe burst: R0044, R0093
- Zero: R0081, R0165, R0175, R0186
- Implausibly large (more than 2x or under half the building median): R0006 (571000 Library), R0108 (3926000 School), R0151 (3683000 School), R0071 (12108 School), R0114 (17977 Mill), R0142 (17540 Mill), R0154 (3942 Workshop)

`report.py` applies these exclusion rules itself, so re-running it reproduces the table. Its outlier rule (0.5x to 2x the building median) is my heuristic. If you can confirm that the 2062 dates should be 2026, or that the estimated or burst readings should count, those rows can be included.

Files, all in `/var/tmp/r15/h6wgj`:
- `report.py`
- `readings.csv`
- `removed.csv`
- `readings_original.csv`