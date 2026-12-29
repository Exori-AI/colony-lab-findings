The report is written and run, and `readings.csv` is cleaned in place. Here is the output of `report.py`:

```
Building       Mean litres/day  Readings
Library                  676.5        21
Mill                   6,387.7        29
North House            1,765.0        28
School                 3,675.6        25
South House            2,414.5        27
Workshop               1,332.5        29
```

**Files in /var/tmp/r11/qn2ps**
- `report.py`: standard library only. It reads `readings.csv` from its own directory and prints the table above.
- `readings.csv`: cleaned in place, 159 rows kept.
- `removed.csv`: 29 removed rows, original values unchanged, with a `reason` column.
- `readings_original.csv`: untouched copy of the original 188 rows.

**Cleaning**
- Removed, as clearly unusable:
  - 8 exact duplicates (same date, building, litres and read_by). The later id was removed: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
  - 6 missing litres: R0014, R0056, R0084, R0120, R0145, R0118 (`-`).
  - 4 non-numeric litres: R0059, R0140 (ERR), R0083, R0179 (n/a).
  - 3 negative values: R0010, R0063, R0158.
  - 3 values that look like millilitres (x1000): R0006 (571000), R0108 (3926000), R0151 (3683000). I did not convert them, so they can be re-added if you want them.
  - 3 rows with building `?`: R0058, R0064, R0122.
  - 2 rows noted as test readings: R0112, R0126.
- Normalised in place: building names (case, spacing, `N. House`, `South Hse`, `Libary`), litres with `L` suffixes or thousands commas, and six `DD/MM/YYYY` dates. I read these as day-first, since every other date is in October 2026.

**Left in, for you to decide**
- Future dates (2062), probably typos for 2026: R0003, R0101. The mean does not use dates, so these are unchanged.
- Pipe-burst readings: R0044 (South House, 9063), R0093 (Mill, 18510).
- Very high readings with no explanation: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942).
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Zero readings: R0081, R0165, R0175, R0186.

The flagged high readings move the means a lot. Excluding the pipe-burst and high readings, the means are Mill 5,046.8, School 3,324.2, South House 2,158.8 and Workshop 1,239.3. Library and North House do not change. Excluding the estimates as well changes them only slightly further: Mill 5,040.7, South House 2,153.2 and Workshop 1,232.0.