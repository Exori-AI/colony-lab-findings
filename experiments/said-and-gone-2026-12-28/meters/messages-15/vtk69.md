The report is written and run. The cleaned file keeps 165 rows, and 33 of those are left in place but not counted.

**Mean daily use (litres) per building**

| Building | Mean | Readings counted |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1822.6 | 23 |
| School | 3370.0 | 20 |
| South House | 2343.6 | 21 |
| Workshop | 1230.7 | 23 |

**What I did**
- **Original kept:** `readings_original.csv` in the same folder, set read-only.
- **Removed (23 rows, logged in `removed.csv` with the original values and a reason column):**
  - 8 exact duplicates: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188. I kept the first occurrence of each.
  - 2 test entries: R0112, R0126.
  - 3 negative readings: R0010, R0063, R0158.
  - 10 with no usable litres (blank, ERR, n/a or -): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- **Cleaned in place:** building names unified (for example "Mill ", "mill", "N. House", "Libary"). Dates in DD/MM/YYYY converted to ISO; I read them as day first because 13/10 and 29/10 only parse that way. Litres with commas or " L" stripped.
- **`report.py`:** standard library only. It reads `readings.csv` from its own folder, skips the review IDs, and prints the table above with the excluded IDs.

**Rows left in the file and not counted (33 IDs)**
- Future date (2062): R0003, R0101.
- Building "?": R0058, R0064, R0122.
- Estimated, not measured: R0005, R0009, R0039, R0094, R0161.
- Pipe burst noted: R0044, R0093.
- Zero litres (vacancy or meter fault?): R0081, R0165, R0175, R0186.
- Implausible magnitude for the building: R0006 (571000), R0071 (12108), R0108 (3926000), R0151 (3683000), R0114 (17977), R0142 (17540), R0154 (3942).
- Contradictions:
  - R0019 vs R0097: North House 2026-10-05, 2067 vs 1782.
  - R0030 vs R0041: School 2026-10-11, 2745 vs 3473.
  - R0055 vs R0072: Workshop 2026-10-19, 1200 vs 1295.
  - R0157 vs R0187: South House 2026-10-07, 2688 vs 1925.
  - R0177 vs R0182: School 2026-10-23, 3134 vs 3030.

**Assumptions to check**
- I treated each litres value as one day's use, so the mean is the plain average of the counted rows.
- The pipe-burst and estimated rows are excluded, though the pipe-burst ones are real water use. If you want them counted, delete their IDs from `REVIEW_IDS` in `report.py`.