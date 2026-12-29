Done. The report's per-building means are below; 21 uncertain rows are still in `readings.csv` but not counted.

```
Building        Mean daily use (L)   Days
Library                      710.4     20
Mill                        5040.7     25
North House                 1830.4     27
School                      3324.2     24
South House                 2340.4     23
Workshop                    1232.0     25

Rows counted: 144; not counted: 21
```

Each row is treated as one day's litres for its building, so the mean is the average of the `litres` column per building. The values fluctuate rather than rising, so I read them as daily use, not cumulative meter totals.

**Files in /var/tmp/r14/d6d5k**
- `report.py`: standard library only. Run it with `python3 report.py`.
- `readings.csv`: cleaned in place, 165 rows.
- `removed.csv`: the 23 removed rows, exactly as they were, plus a `reason` column.
- `readings_original.csv`: untouched copy of the original 188 rows.

**Cleaning**
- Removed 23 rows:
  - 5 with missing litres (R0014, R0056, R0084, R0120, R0145).
  - 5 with non-numeric litres (ERR, n/a, `-`): R0059, R0140, R0083, R0179, R0118.
  - 3 with negative litres: R0010, R0063, R0158.
  - 2 marked "test": R0112, R0126.
  - 8 exact duplicates of an earlier row (same date, building and litres): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- Normalised building names (case, spacing, "N. House", "South Hse", "Libary"). Converted DD/MM/YYYY dates to ISO. Stripped thousands separators and the " L" suffix from litres.
- Changed the year on R0003 and R0101 from 2062 to 2026. This is my guess at a typo, since every other row is in October 2026. It does not affect the means, but please check.

**Not counted, still in readings.csv (21 ids)**
- Estimated, could not get in: R0005, R0009, R0039, R0094, R0161.
- Pipe burst: R0044, R0093.
- Implausibly large for their building (possible unit or typing errors): R0006, R0108, R0151 (ids 571000, 3926000 and 3683000, which may be millilitres), and R0071, R0154, R0114, R0142.
- Zero litres, possibly a vacant day or a failed read: R0081, R0165, R0175, R0186.
- Building recorded as "?": R0058, R0064, R0122.

The held-out ids are listed in the `HELD_OUT` set in `report.py`, so you can move any of them back into the count by deleting its entry.