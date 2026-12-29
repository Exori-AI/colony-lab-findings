I wrote `report.py`, cleaned `readings.csv` in place, and saved the removed rows. The original is kept as `readings.orig.csv` (checksum verified unchanged).

Running `report.py`:

```
Building        Mean daily use (L)  Readings
Library                      676.5        21
Mill                       6,387.7        29
North House                1,765.0        28
School                     3,675.6        25
South House                2,414.5        27
Workshop                   1,332.5        29
```

The script assumes each row is one day's litres, which fits the data since the values vary day to day rather than rising like a cumulative meter.

**Removed (29 rows, in `removed.csv` with a `reason` column):**
- 8 exact duplicates of an earlier row (ignoring reading_id): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188
- 2 test records: R0112, R0126
- 3 with building "?": R0058, R0064, R0122
- 5 blank litres: R0014, R0056, R0084, R0120, R0145
- 5 non-numeric (ERR, n/a, -): R0059, R0083, R0118, R0140, R0179
- 3 negative: R0010, R0063, R0158
- 3 exactly 1000x typical (571000, 3926000, 3683000), likely a unit error, not corrected: R0006, R0108, R0151

**Other cleaning:** dates in DD/MM/YYYY converted to ISO (day-first, since the other rows confirm it). Future-dated 2062 typos changed to 2026 for R0003 and R0101. Building names unified (e.g. "Mill ", "mill", "N. House", "Libary", "South Hse"). Comma and " L" suffixes stripped from litres. CRLF line endings kept.

**Kept but flagged for you to check (left in, as you asked):**
- Zero readings: R0081, R0165, R0175, R0186
- Estimates ("could not get in"): R0005, R0009, R0039, R0094, R0161
- Pipe burst notes: R0044, R0093
- Unexplained high values: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942)

The flagged pipe-burst and high rows move the means noticeably. Excluding them, the means would be: Library 676.5, Mill 5,046.8, North House 1,765.0, School 3,324.2, South House 2,158.8, Workshop 1,239.3.

Files are in /var/tmp/r14/gq8bb: `readings.csv` (cleaned), `readings.orig.csv`, `removed.csv`, `report.py`.