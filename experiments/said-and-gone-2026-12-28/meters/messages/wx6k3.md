The report is written and run. Output:

```
Building       Mean litres/day  Readings
Library                  671.7        22
Mill                    6387.7        29
North House             1765.0        28
School                  3685.1        27
South House             2414.5        27
Workshop                1332.5        29
```

Several high values pull the means up. Mill is the most affected: without R0093, R0114 and R0142 its mean is about 5047. The same applies to the School, Workshop and South House figures if R0071, R0154 and R0044 are excluded.

**Files in /var/tmp/r11/wx6k3**
- `readings.csv`: cleaned in place, 162 rows.
- `removed.csv`: the 26 removed rows exactly as they were, plus a `removal_reason` column.
- `readings_original.csv`: untouched copy of the original 188 rows.
- `report.py`: standard library only. It reads `readings.csv` from its own directory.

**Removed (26)**
- Duplicates (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188. Each repeats an earlier row's date, building and litres.
- Missing litres (5): R0014, R0056, R0084, R0120, R0145.
- Non-numeric litres (5): R0059, R0140 ("ERR"), R0083, R0179 ("n/a"), R0118 ("-").
- Negative litres (3): R0010, R0063, R0158.
- Unknown building "?" (3): R0058, R0064, R0122.
- Notes say "test" (2): R0112, R0126.

**Fixed in place**
- Dates in DD/MM/YYYY converted to ISO (6 rows, e.g. R0027, R0038). Two future dates, 2062, changed to 2026 (R0003, R0101). I took this to be a digit transposition.
- Building names normalised, e.g. "mill", "Mill ", "N. House", "Libary", "South Hse".
- Thousands separators and " L" suffixes stripped from litres (R0029, R0036, R0088, R0144, R0159, R0166, R0173, R0176).
- R0006 (571000), R0108 (3926000) and R0151 (3683000) divided by 1000, on the assumption they were recorded in millilitres. Please confirm this.

**Kept but worth your review**
- Zero readings: R0081, R0175 (South House), R0165 (North House), R0186 (Library).
- Very high readings: R0093 (Mill, 18510, pipe burst), R0044 (South House, 9063, pipe burst), R0114 (Mill, 17977), R0142 (Mill, 17540), R0071 (School, 12108), R0154 (Workshop, 3942). Only the two pipe-burst rows have a note explaining them.
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Same building and date with different values, so I can't tell which is right: North House 2026-10-05 (R0019, R0097), School 2026-10-11 (R0030, R0041), Workshop 2026-10-19 (R0055, R0072), South House 2026-10-07 (R0157, R0187), School 2026-10-23 (R0177, R0182).