The report script is written and runs. Cleaning kept 157 rows and removed 31.

Mean daily use per building (litres):

| Building | Mean (L/day) | Readings |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 5954.8 | 28 |
| North House | 1765.0 | 28 |
| School | 3675.6 | 25 |
| South House | 2158.8 | 26 |
| Workshop | 1332.5 | 29 |

The Mill figure is inflated by two unexplained readings, R0114 (17977 L) and R0142 (17540 L). Without them the Mill mean would be about 5,050 L. I kept them because they have no note, but they're probably leak-type events like the two I removed.

**What I did**
- Kept an untouched copy at `readings_original.csv`.
- Cleaned `readings.csv` in place. Building names are normalised (e.g. "mill", "N. House", "South Hse", "Libary" are mapped to the six buildings). Litres with commas or " L" suffixes are converted to plain integers. Slash dates (DD/MM/YYYY) are converted to ISO.
- Wrote `removed.csv` with the original values for each removed row and a `reason` column.
- Wrote `report.py`. It reads `readings.csv` from its own directory and prints the table above.

**Removed (31 rows)**
- Blank, "ERR", "n/a" or "-" litres (10): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- Negative litres (3): R0010, R0063, R0158.
- Implausible 1000x values (3): R0006, R0108, R0151. I removed these rather than dividing by 1000, since that would be a guess.
- Building recorded as "?" (3): R0058, R0064, R0122.
- Test records (2): R0112, R0126.
- Exact duplicates of an earlier row (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- Pipe burst notes (2): R0044, R0093. This is a judgement call. They're real meter values but not typical use. If you want them counted, copy them back from `removed.csv`.

**Kept but worth a look**
- Estimated readings (5): R0005, R0009, R0039, R0094, R0161.
- Zero litres (4): R0081, R0165, R0175, R0186.
- Dates in 2062, probably typos for 2026 (2): R0003, R0101.
- High values with no note (3): R0071 (School, 12108 L), R0114 (Mill), R0142 (Mill).
- R0154 (Workshop, 3942 L), also high with no note.