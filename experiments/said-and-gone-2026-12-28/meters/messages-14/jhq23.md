The mean daily use per building, from the cleaned data, is:

| Building | Mean daily use (litres) | Rows counted |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1830.4 | 27 |
| School | 3324.2 | 24 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

I treated each row's `litres` value as one day's use, since the values are in the range of daily use, not cumulative meter totals. The mean is over counted rows only: 144 of 188 original rows.

**What I did in `/var/tmp/r14/jhq23`:**
- `readings_original.csv`: untouched copy of the original, made read-only.
- `readings.csv`: cleaned in place. Building names are normalised (for example `mill`, `SOUTH HOUSE`, `Libary`, `N. House`). Dates in DD/MM/YYYY are converted to ISO, and the two `2062` dates are set to 2026 because that year is in the future. Thousands separators and `L` suffixes are stripped. I also added a `review` column: blank means counted, and a reason means held back.
- `removed.csv`: 20 rows removed, each kept exactly as it was in the original, with a `removal_reason` column:
  - 8 exact duplicates of an earlier row: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
  - 10 with no usable litres value (blank, `n/a`, `-`, `ERR`): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
  - 2 `test` entries: R0112, R0126.
- `report.py`: standard library only. It reads `readings.csv` from its own directory and skips held rows.

**Held back, not counted (24 rows, still in `readings.csv`):**
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Implausibly large, possibly mL: R0006 (Library), R0108 and R0151 (School).
- More than 2× the building median, including the two marked "pipe burst": R0044, R0071, R0093, R0114, R0142, R0154.
- Negative: R0010, R0063, R0158 (all Library).
- Zero: R0081, R0165, R0175, R0186.
- Building is `?`: R0058, R0064, R0122.

The 2× median cut-off is my choice; it cleanly separated the outliers in the data. If you want estimated readings counted, or a different outlier rule, the held ids above are the ones that would change.