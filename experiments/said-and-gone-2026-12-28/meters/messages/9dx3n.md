`report.py` is written and run. The cleaned `readings.csv` has 159 rows, down from 188.

**Output of `report.py`:**

```
Building       Readings   Mean daily use (L)
Library              21                676.5
Mill                 29               6387.7
North House          28               1765.0
School               25               3675.6
South House          27               2414.5
Workshop             29               1332.5
```

I checked these with a separate calculation and they match.

**What changed**
- **Original kept:** `/var/tmp/r11/9dx3n/readings.original.csv` is a byte-identical, read-only copy of the input.
- **Cleaned in place:** `readings.csv`. Dates are ISO (`DD/MM/YYYY` converted). Building names are normalised (case, spacing, `N. House`, `South Hse`, `Libary`). Thousands separators and ` L` suffixes are stripped from litres. Two dates typed as `2062` (R0003, R0101) are corrected to `2026`, since they are a digit transposition and every other row is October 2026.
- **Removed:** `removed.csv` holds the 29 removed rows exactly as they were, with a `reason` column.
  - 3 rows with an unknown building (`?`): R0058, R0064, R0122.
  - 10 rows with blank, `ERR`, `n/a` or `-` litres.
  - 3 negative readings: R0010, R0063, R0158.
  - 3 readings about 1000x normal (probably mL entered as L): R0006, R0108, R0151. I did not divide them by 1000, since that would be a guess.
  - 2 test entries (R0112, R0126).
  - 8 exact duplicates (same date, building and litres as an earlier row): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.

**Kept but worth a look** (I was not sure, so they stay in the data)
- Zeros: R0081 (South House), R0165 (North House), R0175 (South House), R0186 (Library).
- Pipe bursts noted in the file: R0044 (South House, 9063) and R0093 (Mill, 18510).
- Unexplained high values: R0114 (Mill, 17977), R0142 (Mill, 17540), R0071 (School, 12108), R0154 (Workshop, 3942).
- Estimated readings: R0005, R0009, R0039, R0094, R0161.

These matter for the means. Excluding the rows listed above gives: Library 710.4, Mill 5046.8, North House 1830.4, School 3324.2, South House 2338.7, Workshop 1239.3. Mill moves the most, from 6387.7 to 5046.8.

**Assumption:** each row is one day's litres for that building, so the mean is a plain average of the rows per building.