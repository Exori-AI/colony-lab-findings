`report.py` runs and gives these mean daily use figures, with held-back rows left out:

```
Building       Mean daily use (L)   Readings
Library                     710.4         20
Mill                       5040.7         25
North House                1830.8         25
School                     3324.2         24
South House                2340.4         23
Workshop                   1232.0         25
```

I treated each `litres` value as one day's use, since the figures don't accumulate over time.

**What I did in /var/tmp/r15/mwbvc**
- `readings_original.csv`: untouched copy of the original file.
- `readings.csv`: cleaned in place, 165 rows, CRLF line endings kept. Building names are normalised (case, spacing, "N. House", "South Hse", "Libary"). Dates are ISO (slash dates read as DD/MM). Values lose the " L" suffix and thousands commas.
- `removed.csv`: 23 rows, each as it was in the original with a `reason` column added. I checked that each matches the original text.
- `report.py`: standard library only. It skips the held IDs listed in `HELD_FOR_REVIEW`.

**Removed (23), only where I was sure**
- Empty litres (5): R0014, R0056, R0084, R0120, R0145
- Non-numeric litres (5): R0059, R0083, R0118, R0140, R0179
- Negative litres (3): R0010, R0063, R0158
- Test entries (2): R0112, R0126
- Exact duplicates (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188. The earlier row of each pair is kept.

**Held in the file, not counted (23), for you to decide**
- Zero reading: R0081, R0165, R0175, R0186
- Possible mL/L unit error (about 1000x): R0006, R0108, R0151
- Unknown building "?": R0058, R0064, R0122
- Date in the future (2062): R0003, R0101
- Pipe burst noted: R0044, R0093. These are real water use but not normal use.
- Marked estimated: R0005, R0009, R0039, R0094, R0161
- More than 3x the building median, no explanation: R0071, R0114, R0142, R0154

If you resolve any of these, remove the ID from `HELD_FOR_REVIEW` in `report.py` and the figures will update.