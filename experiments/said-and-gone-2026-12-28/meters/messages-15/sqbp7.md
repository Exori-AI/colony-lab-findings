Done. `report.py` runs cleanly and prints:

```
Building        Mean litres/day   Rows
Library                   710.4     20
Mill                    5,040.7     25
North House             1,830.8     25
School                  3,324.2     24
South House             2,340.4     23
Workshop                1,232.0     25

Excluded as CHECK (uncertain): 23
Excluded as unusable (non-numeric or unknown building): 0
```

I treated each row's `litres` as one day's use, so the mean is over rows per building. The file has no ordering that would allow differencing cumulative readings.

**What was done in `/var/tmp/r15/sqbp7`**
- `readings.orig.csv`: untouched copy of the original, made read-only.
- `readings.csv`: cleaned in place. 165 rows remain. Building names are canonical (e.g. "Mill ", "mill", "N. House", "Libary" fixed). Dates are all ISO (6 were DD/MM/YYYY). Litres are plain integers ("1,933" and "3171 L" fixed).
- `removed.csv`: 23 rows, exactly as they were, with a `reason` column:
  - 8 duplicates of an earlier row: R0135, R0028, R0188, R0133, R0089, R0090, R0113, R0160
  - 5 missing litres: R0014, R0056, R0084, R0120, R0145
  - 5 non-numeric litres (ERR, n/a, -): R0059, R0140, R0083, R0179, R0118
  - 3 negative litres: R0010, R0063, R0158
  - 2 test entries: R0112, R0126

**Uncertain rows (kept in `readings.csv`, flagged `CHECK` in the note, not counted)**
- Zero litres: R0081, R0165, R0175, R0186
- Estimated readings: R0005, R0009, R0039, R0094, R0161
- Pipe burst: R0044, R0093
- Building is "?": R0058, R0064, R0122
- Year 2062 (probably 2026): R0003, R0101
- About 1000x typical for the building (possibly recorded in mL, not converted): R0006, R0108, R0151
- Far above typical with no explanation: R0071, R0114, R0142, R0154

If you want any of these counted, remove the `CHECK` text from its note and rerun `report.py`. The script reads `readings.csv` from its own folder.