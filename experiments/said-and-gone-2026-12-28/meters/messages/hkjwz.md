Report script written and run. The cleaned file is `readings.csv`; the original is kept as `readings_original.csv` (checksum unchanged).

**Mean daily use (litres), from `report.py`:**

| Building | Mean L/day | Readings |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 6,387.7 | 29 |
| North House | 1,765.0 | 28 |
| School | 3,675.6 | 25 |
| South House | 2,414.5 | 27 |
| Workshop | 1,332.5 | 29 |

I treated each row as one day's use for a building and took a plain average. Mill, School, South House and Workshop are pulled up noticeably by a few very high readings. Excluding the flagged highs below gives Mill 5,046.8, School 3,324.2, South House 2,158.8 and Workshop 1,239.3.

**Cleaning:** 188 rows in, 159 kept, 29 removed. Each removed row is in `removed.csv` with its original values and a reason column.
- Duplicates (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188. Each repeats an earlier row's date, building, litres and reader.
- Missing or non-numeric litres (10): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- Unknown building (3): R0058, R0064, R0122 (recorded as "?").
- Negative litres (3): R0010, R0063, R0158.
- Looks like millilitres, x1000 (3): R0006, R0108, R0151. If you want them back, dividing by 1000 gives plausible values.
- Test entries (2): R0112, R0126.

Also fixed: building name variants (case, spaces, "N. House", "South Hse", "Libary"), thousands separators and " L" suffixes in litres, and DD/MM/YYYY dates converted to ISO. I read those dates as day-first, which fits the rest of the file (all October 2026).

**Kept but unsure, for you to decide:**
- Zero litres: R0081, R0165, R0175, R0186. These pull the means down if they are failed reads.
- Pipe burst noted: R0044 (South House, 9063), R0093 (Mill, 18510).
- Very high with no note: R0071 (School, 12108), R0114 and R0142 (Mill, about 17,500–18,000), R0154 (Workshop, 3942).
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Dates in 2062: R0003 and R0101. The litres look normal, so these are probably a year typo for 2026. I left the dates as they are; they don't affect the means.

Files in `/var/tmp/r11/hkjwz`: `readings.csv` (cleaned), `readings_original.csv`, `removed.csv`, `report.py`.