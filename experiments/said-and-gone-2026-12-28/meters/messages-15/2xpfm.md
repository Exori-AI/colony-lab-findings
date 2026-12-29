report.py is written and run. Mean daily use by building, from 137 counted readings:

| Building | Mean (L/day) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5046.8 | 26 |
| North House | 1822.6 | 23 |
| School | 3370.0 | 20 |
| South House | 2341.6 | 22 |
| Workshop | 1238.7 | 26 |

Files in /var/tmp/r15/2xpfm:
- `report.py`: standard library only. Reads `readings.csv` from its own folder, skips rows whose note starts with `HOLD`, and prints the means.
- `readings.csv`: cleaned in place, 165 rows. Dates are ISO, building names are canonical, and commas and " L" suffixes are stripped from litres.
- `removed.csv`: the 23 rows taken out, as they were, with a `reason` column.
- `readings_original.csv`: untouched copy of the original.

**Removed (23):** 8 exact duplicates of an earlier row (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188); 5 blank litres (R0014, R0056, R0084, R0120, R0145); 5 text placeholders (ERR, n/a, "-"; R0059, R0083, R0118, R0140, R0179); 3 negative Library readings (R0010, R0063, R0158); 2 "test" readings (R0112, R0126).

**Held, not counted (28 rows, still in readings.csv, marked HOLD):**
- Unknown building "?": R0058, R0064, R0122
- Dates in 2062: R0003, R0101
- Zero litres: R0081, R0165, R0175, R0186
- Implausibly large: R0006 (571000), R0108 (3926000), R0151 (3683000), which look like unit errors. Also R0071, R0114, R0142, R0154, R0044 and R0093 (the last two have "pipe burst" notes).
- Contradictions (same building and date, different litres), both rows held in each pair:
  - North House 2026-10-05: R0019 vs R0097
  - School 2026-10-11: R0030 vs R0041
  - Workshop 2026-10-19: R0055 vs R0072
  - South House 2026-10-07: R0157 vs R0187
  - School 2026-10-23: R0177 vs R0182

**Choices to check:**
- I read each litres value as one day's use, since the readings fluctuate rather than rising like a meter total.
- Dates like 13/10/2026 are read as day-first. Every such date fits October, and 29/10 only works that way.
- Five "estimated" rows are counted: R0005, R0009, R0039, R0094, R0161. Three of them are the same round 1300 for Workshop. Say if you want estimates excluded.
- To count a held row, delete its HOLD prefix in readings.csv and rerun report.py.