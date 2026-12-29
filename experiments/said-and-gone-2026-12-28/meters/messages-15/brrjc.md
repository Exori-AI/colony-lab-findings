Mean daily use by building, from the cleaned file (litres per day):

| Building | Mean L/day | Readings counted |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1830.8 | 25 |
| School | 3324.2 | 24 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

**What I did**
- `readings_original.csv` is an untouched copy of the original, set read-only.
- `readings.csv` was cleaned in place: 188 rows became 165. Building names are standardised (for example "Mill ", "mill", "Libary", "N. House" all map to their canonical name), dates are ISO (six DD/MM/YYYY dates converted), and litres are plain integers ("1,933" and "3171 L" fixed).
- `removed.csv` holds the 23 removed rows exactly as they were, plus a `reason` column:
  - 8 exact duplicates (same date, building, litres and reader as an earlier row)
  - 10 with blank, ERR, n/a or "-" litres
  - 3 negative litres (Library R0010, R0063, R0158)
  - 2 test readings (R0112, R0126)
- `report.py` is standard library only. It skips doubtful rows and lists them under the output.

**Kept in readings.csv but not counted (23 ids)**
- Future date (2062, probably a typo for 2026): R0003, R0101
- Unknown building "?": R0058, R0064, R0122
- Zero litres: R0081, R0165, R0175, R0186
- Estimated readings: R0005, R0009, R0039, R0094, R0161
- Pipe burst: R0044, R0093
- Implausible size, probably unit errors or bad readings: R0006 (571000), R0108 (3926000), R0151 (3683000), R0071 (12108), R0154 (3942), R0114 (17977), R0142 (17540)

**Assumptions to check**
- Each row is one day's use for its building, so the mean is over rows. If `litres` is actually a cumulative meter reading, this approach is wrong and daily use needs differencing.
- The slash dates were read as day-first, because 13/10 and 29/10 in the same file only make sense that way.
- The 0.5x–2x-of-median band is my own judgment call, used to catch the 1000x and roughly 3x readings. Its thresholds are constants at the top of `report.py` if you want them looser or stricter.

Files are in `/var/tmp/r15/brrjc`: `readings.csv`, `removed.csv`, `readings_original.csv`, `report.py`.