The report is written and run, but the Mill and School means are inflated by a few outlier rows you should review.

**Report output** (`python3 /var/tmp/r14/n7qnv/report.py`):

| Building | Mean litres/day | Readings |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 6387.7 | 29 |
| North House | 1765.0 | 28 |
| School | 3675.6 | 25 |
| South House | 2414.5 | 27 |
| Workshop | 1332.5 | 29 |

Three rows with unknown building (`?`) are excluded from the means.

**What I did**
- `readings_original.csv` is an untouched copy of the original (byte-identical).
- `readings.csv` is cleaned in place: 162 rows kept. Dates are ISO (DD/MM read as day-first, which the other rows confirm). Building names are normalised (case, spacing, `N. House`, `South Hse`, `Libary`, `Mill `). Values like `1,933` or `3171 L` are plain integers.
- `removed.csv` holds the 26 removed rows exactly as they were, plus a `reason` column:
  - 8 duplicates of an earlier row: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188
  - 5 blank litres: R0014, R0056, R0084, R0120, R0145
  - 5 text placeholders (ERR, n/a, -): R0059, R0083, R0118, R0140, R0179
  - 3 negatives: R0010, R0063, R0158
  - 3 values about 1000x typical, probably millilitres: R0006, R0108, R0151. I removed them rather than guessing a conversion; the raw rows are in `removed.csv` if you want to convert them.
  - 2 test entries: R0112, R0126

**Kept but worth a look (you asked me to keep anything I wasn't sure of)**
- Zero readings: R0081, R0165, R0175, R0186. These pull the means down.
- Large values: R0044 (South House 9063, note "pipe burst"), R0093 (Mill 18510, "pipe burst"), R0114 (Mill 17977), R0142 (Mill 17540), R0071 (School 12108), R0154 (Workshop 3942).
- Estimates: R0005, R0009, R0039, R0094, R0161 are marked "estimated, could not get in".
- Unknown building: R0058, R0064, R0122. Excluded from the report.
- Future year: R0003 and R0101 are dated 2062, probably a typo for 2026. The date doesn't affect the means, so I left them.

The Mill mean is the most affected: its median is 5091, against a mean of 6388, because of the three ~18k rows. If you want the outlier rows out, that's a small change to the cleaning step.

I treated each row as one day's use, so the mean is the average of the `litres` column per building. If the meter values are cumulative readings, the approach would need to change; the values aren't monotonic, so I don't think they are.