Report output, using the cleaned file:

```
Mean daily use per building (litres)
  Library         710.4 L/day  (n=20)
  Mill           5046.8 L/day  (n=26)
  North House    1830.8 L/day  (n=25)
  School         3324.2 L/day  (n=24)
  South House    2338.7 L/day  (n=24)
  Workshop       1239.3 L/day  (n=28)
```

I took each row's `litres` value as that day's use and averaged per building.

**Files in /var/tmp/r15/dk2ft**
- `report.py`: standard library only. It reads `readings.csv` from its own directory and prints the means above, plus the ids it skipped.
- `readings.csv`: cleaned in place, 165 rows, CRLF line endings kept.
- `removed.csv`: 23 removed rows, unchanged, with a `reason` column.
- `readings_original.csv`: untouched copy of the original 188 rows.

**Fixed in place (format only)**
- Building names normalised: case, trailing and double spaces, `N. House`, `South Hse`, `Libary`.
- Six day-first dates (`01/10/2026` etc.) converted to ISO. Every other date is in October, so day-first is the only sensible reading.
- Eight litres values with `1,933`-style separators or ` L` suffixes converted to plain numbers.

**Removed (23, sure)**
- Exact duplicates (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188. Each copy matches an earlier row on date, building, litres, reader and note.
- Missing litres (5): R0014, R0056, R0084, R0120, R0145.
- Non-numeric (5): R0059, R0140 (ERR), R0118 (-), R0083, R0179 (n/a).
- Negative (3): R0010, R0063, R0158.
- Test entries (2): R0112, R0126.

**Kept but not counted (18, unsure)**
- Unknown building `?`: R0058, R0064, R0122.
- Dates in 2062: R0003, R0101.
- Zero litres: R0081, R0165, R0175, R0186.
- Implausible values more than 3x the building's median: R0006 (571000), R0108 (3926000), R0151 (3683000), R0071 (12108), R0154 (3942), R0044 (9063, pipe burst), R0093 (18510, pipe burst), R0114 (17977), R0142 (17540).

The 3x cut-off separates these cleanly; the next-largest ratio among the other rows is about 2x. `report.py` applies the same rules, so these rows stay out of the means without being deleted.

**Judgement calls to check**
- Five estimated readings are counted: R0005, R0009, R0039, R0094, R0161. They are not measured, but they are plausible values. Say if you want them excluded.
- I treated `N. House` as North House.