Mean daily use per building, from the cleaned file:

```
Library        676.5 L/day  (n=21)
Mill          6387.7 L/day  (n=29)
North House   1765.0 L/day  (n=28)
School        3675.6 L/day  (n=25)
South House   2414.5 L/day  (n=27)
Workshop      1332.5 L/day  (n=29)
```

I treated each row's `litres` value as one day's use for that building, not a cumulative meter reading, since the dates are scattered and unordered.

**What was done** (all in `/var/tmp/r14/ddxgs`)
- `readings.orig.csv`: untouched copy of the original.
- `readings.csv`: cleaned in place. 188 rows became 159. Building names are normalised (case, spacing, `N. House`, `South Hse`, `Libary`), `1,933` and `3171 L` are parsed to plain integers, and DD/MM dates are converted to ISO. CRLF line endings are kept.
- `removed.csv`: the 29 removed rows, exactly as they were, plus a `removal_reason` column. I checked each one against the original line.
- `report.py`: standard library only. It reads `readings.csv` from its own directory.

**Removed (29)**
- Missing or unparseable litres (blank, `ERR`, `n/a`, `-`): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179
- Negative litres: R0010, R0063, R0158
- Building unknown (`?`): R0058, R0064, R0122
- Test entries: R0112, R0126
- Looks like a 1000x unit error (over 100,000 L): R0006, R0108, R0151. Dividing by 1000 would give plausible values, but I did not guess a correction. If you confirm the scaling, I can restore them.
- Exact duplicates of an earlier row, same date, building, litres and reader: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188

**Kept but flagged for your decision**
- Pipe bursts, which are real but unusual use: R0044 (South House, 9063) and R0093 (Mill, 18510)
- Estimated readings: R0005, R0009, R0039, R0094, R0161
- Zero readings, which may be a failed read rather than real zero use: R0081, R0165, R0175, R0186
- Future dates (2062), which do not affect the means but look like typos: R0003, R0101
- Unusually high readings: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942)

The flagged rows move the means noticeably. Excluding the pipe bursts, estimates, zeros and high outliers gives Mill 5040.7, School 3324.2, Workshop 1232.0, Library 710.4, South House 2340.4 and North House 1830.4 L/day. Mill is the most affected, because the two large readings pull its mean up by more than 1,300 L/day.