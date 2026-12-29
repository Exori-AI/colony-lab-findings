The cleaned `readings.csv` is in place and `report.py` runs. Mean daily use per building, in litres:

| Building | Mean L/day | Readings |
|---|---|---|
| Library | 703.7 | 21 |
| Mill | 5040.7 | 25 |
| North House | 1830.4 | 27 |
| School | 3361.2 | 26 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

The original is saved as `readings.csv.orig` in the same folder. The cleaned file has 147 of the 188 original rows, with ISO dates, canonical building names and integer litres.

Calls I made that you may want to check:
- **Each row is one day's use.** The values don't rise over time, so I didn't treat them as cumulative meter readings.
- **Dates:** slash dates are DD/MM/YYYY (the 13/10 and 29/10 entries confirm it), and the 2062 years are read as 2026.
- **Unit errors:** three readings were exactly 1000 times the normal level (Library 571000, School 3926000 and 3683000). I divided them by 1000 (R0006, R0108, R0151).
- **Dropped rows:**
  - Missing, non-numeric or negative litres (ERR, n/a, -, blank, -837 and similar).
  - Unknown building ("?", three rows).
  - Zero readings (four rows), treated as failed reads.
  - Test readings (two rows).
  - Pipe-burst rows (R0044, R0093), since they are abnormal loss rather than normal use.
  - Estimated readings (five rows).
  - Eight exact duplicates.
  - Four values more than twice their building's median (R0071, R0114, R0142, R0154).

Keeping the excluded pipe-burst, estimated and high-outlier rows would raise the means noticeably, most of all Mill (about 6,400 L/day rather than 5,041).