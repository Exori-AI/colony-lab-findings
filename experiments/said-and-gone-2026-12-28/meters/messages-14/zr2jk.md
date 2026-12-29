`report.py` runs cleanly. The mean daily use per building, in litres:

```
Library: 710.4 litres/day (n=20)
Mill: 5040.7 litres/day (n=25)
North House: 1830.4 litres/day (n=27)
School: 3324.2 litres/day (n=24)
South House: 2340.4 litres/day (n=23)
Workshop: 1232.0 litres/day (n=25)
```

**Assumption to check:** I treated each row's litres value as that day's use. The readings are not cumulative (they rise and fall), so differencing them would not give daily use.

**Files in /var/tmp/r14/zr2jk**
- `readings.csv`: cleaned in place, 165 rows. CRLF line endings kept.
- `removed.csv`: 23 removed rows, original values as they were, plus a `reason` column.
- `readings_original.csv`: untouched copy of the original, set read-only.
- `report.py`: standard library only. It applies the same exclusions as the doubtful list below, so the figures above leave those rows out.

**Cleaning**
- Normalised: mixed date formats (DD/MM/YYYY read as day first, since every row is in October 2026), thousands separators and " L" suffixes on litres, and building name variants such as "mill", "Libary", "South Hse" and "N. House".
- Removed (23): 8 duplicates of an earlier row (same date, building, litres and reader), 4 test/junk rows, 3 negative readings, and 8 with blank, "ERR", "n/a" or "-" litres.
- Judgment call: dates 2062-10-10 (R0003) and 2062-10-04 (R0101) were changed to 2026. The year looks like a transposition, but the rows are kept and it does not affect the figures.

**Doubtful rows: left in readings.csv, not counted (21)**
- Estimated, per note: R0005, R0009, R0039, R0094, R0161
- Pipe burst, per note: R0044, R0093. R0114 and R0142 (Mill, 17977 and 17540) look like the same event but have no note.
- Zero litres: R0081, R0165, R0175, R0186
- Building is "?": R0058, R0064, R0122
- Far above the building's median, probably a unit or entry error: R0006 (571000 Library), R0108 (3926000 School), R0151 (3683000 School), R0071 (12108 School), R0154 (3942 Workshop)

Dropping those 21 from the calculation rather than counting them is my choice. If you want any of them counted, tell me which and I can change the rule.