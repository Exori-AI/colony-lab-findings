The report is written and run. The per-building means are below. Six high values I wasn't sure about are still in the means and they pull some of them up.

**Mean daily use (litres), from `report.py`:**

| Building | Readings | Mean daily use (L) |
|---|---|---|
| Library | 21 | 676.5 |
| Mill | 29 | 6387.7 |
| North House | 28 | 1765.0 |
| School | 25 | 3675.6 |
| South House | 27 | 2414.5 |
| Workshop | 29 | 1332.5 |

I assumed each row's `litres` is that day's use, not a cumulative meter dial reading. The values look like daily figures, so tell me if that's wrong.

Without the six flagged high values (R0044, R0093, R0114, R0142, R0071, R0154), the means are: Mill 5046.8, South House 2158.8, School 3324.2, Workshop 1239.3. The other four are unchanged.

**What I did in `/var/tmp/r14/cbq29`:**
- `readings_original.csv` is an untouched copy of the original (same sha256).
- `readings.csv` is cleaned in place: 159 rows kept. Building names are normalised (case, whitespace, "N. House", "South Hse", "Libary"), DD/MM dates are converted to ISO (6 rows), and "L" suffixes and thousands commas are stripped from litres.
- `removed.csv` holds the 29 removed rows exactly as they appeared, plus a `removal_reason` column:
  - 8 duplicates (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188)
  - 10 missing or non-numeric litres (R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179)
  - 3 negative values (R0010, R0063, R0158)
  - 3 unknown building "?" (R0058, R0064, R0122)
  - 2 test readings (R0112, R0126)
  - 3 values about 1000x typical (R0006, R0108, R0151). These look like millilitres. I removed them rather than guessing a /1000 correction, so they can be recovered from `removed.csv` if you want that.

**Left in and flagged for you to check:**
- Pipe bursts (per the notes): R0044 (South House, 9063), R0093 (Mill, 18510)
- High values with no explanation: R0114 (Mill, 17977), R0142 (Mill, 17540), R0071 (School, 12108), R0154 (Workshop, 3942)
- Zero readings: R0081, R0165, R0175, R0186
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161
- Year typo, date left as recorded: R0003 and R0101 are dated 2062

Report.py reads `readings.csv` from its own directory, so it runs from any working directory.