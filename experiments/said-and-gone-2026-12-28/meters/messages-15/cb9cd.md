The report is written and runs. Mean daily use per building (132 of 188 rows counted):

| Building | Mean litres/day | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5,040.7 | 25 |
| North House | 1,822.6 | 23 |
| School | 3,370.0 | 20 |
| South House | 2,343.6 | 21 |
| Workshop | 1,230.7 | 23 |

I took each row's litres as that day's use, so the mean is a simple average of the counted rows.

**Files in /var/tmp/r15/cb9cd**
- `readings.csv`: cleaned in place. It has a new `review` column; 33 rows are flagged there and left out of the mean.
- `removed.csv`: 23 removed rows with their original values and a `reason` column.
- `readings.original.csv`: untouched copy of the original, set read-only.
- `report.py`: standard library only; it reads `readings.csv` and skips flagged rows.

**Cleaning**
- Removed (23): 10 with blank, `ERR`, `n/a` or `-` litres; 3 negative (R0010, R0063, R0158); 2 test readings (R0112, R0126); 8 exact duplicates of an earlier row (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188).
- Fixed in place: `1,933`-style and `3171 L`-style values converted to plain numbers; building names normalised (`mill`, `Mill `, `N. House`, `Libary`, `SOUTH HOUSE` and similar); six `DD/MM/YYYY` dates converted to ISO.

**Flagged, kept in the file but not counted**
- Future dates (2062): R0003, R0101
- Building is `?`: R0058, R0064, R0122
- Zero litres: R0081, R0165, R0175, R0186
- Estimated readings: R0005, R0009, R0039, R0094, R0161
- Pipe bursts: R0044, R0093
- Probably millilitres: R0006, R0108, R0151
- Far above the building's normal range: R0071, R0114, R0142, R0154

The estimated and pipe-burst rows are a judgement call. Clearing their `review` value would bring them back into the means.

**Contradictions**
Five pairs of rows give different litres for the same building on the same date. I flagged both rows in each pair:
- R0019 vs R0097 (North House, 2026-10-05: 2067 vs 1782)
- R0030 vs R0041 (School, 2026-10-11: 2745 vs 3473)
- R0055 vs R0072 (Workshop, 2026-10-19: 1200 vs 1295)
- R0157 vs R0187 (South House, 2026-10-07: 2688 vs 1925)
- R0177 vs R0182 (School, 2026-10-23: 3134 vs 3030)

After cleaning, no counted rows contradict each other.