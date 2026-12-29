The report is written and run, and the cleaned file, removed-rows file and untouched backup are all in place. Six Library/Mill/etc. rows I'm unsure about are left in for you to decide (listed below).

**Output of `report.py`** (`/var/tmp/r14/b9vsk/report.py`)

| Building | Readings | Mean litres/day |
|---|---|---|
| Library | 21 | 676.5 |
| Mill | 29 | 6387.7 |
| North House | 28 | 1765.0 |
| School | 25 | 3675.6 |
| South House | 27 | 2414.5 |
| Workshop | 29 | 1332.5 |

Three readings with unknown building (R0058, R0064, R0122) are skipped and named in the output.

**Files**
- `/var/tmp/r14/b9vsk/readings.csv`: cleaned, 162 rows.
- `/var/tmp/r14/b9vsk/removed.csv`: 26 rows exactly as they were, plus a `reason` column.
- `/var/tmp/r14/b9vsk/readings_original.csv`: untouched copy of the original 188 rows.

**What was removed (26)**
- Duplicates of an earlier row, same date, building, litres and reader (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- Missing or non-numeric litres (10): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- Negative litres (3): R0010, R0063, R0158.
- Implausible values about 100x or more the building median (3): R0006 (571000 Library), R0108 (3926000 School), R0151 (3683000 School).
- Test entries (2): R0112, R0126.

**What was fixed in place (kept rows)**
- Building names unified, e.g. "Mill ", "mill", "N. House", "South Hse", "Libary" mapped to the standard names.
- Slash dates read as day/month (every such date falls in October 2026 that way) and converted to ISO.
- Thousands separators and " L" suffixes stripped from litres.

**Kept but needs your call**
- Dates in 2062, likely a typo for 2026, left unchanged: R0003, R0101.
- Building "?": R0058, R0064, R0122.
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161.
- Pipe-burst notes: R0044, R0093.
- Very high values, no note: R0071 (12108 School), R0154 (3942 Workshop), R0114 (17977 Mill), R0142 (17540 Mill).
- Zero readings: R0081, R0165, R0175, R0186.

These flagged rows move the means noticeably. Excluding them gives Mill 5041 (vs 6388), School 3324 (vs 3676), Workshop 1232 (vs 1333), Library 710 (vs 677), North House 1830 (vs 1765), South House 2340 (vs 2414). Mill is the most affected: three values around 18,000 L pull its mean up by over 1,300 L. The report includes everything still in the file, as you asked.

The cleaning pass was a one-off script and I didn't save it; I can add it if you want it repeatable.