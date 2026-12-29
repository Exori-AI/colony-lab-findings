The report runs and cleaning is done. Everything is in `/var/tmp/r14/4cmsj`.

**Report output (`python3 report.py`):**

```
Building        Days    Mean daily use (L)
Library           20                 710.4
Mill              25                5040.7
North House       25                1830.8
School            24                3324.2
South House       23                2340.4
Workshop          25                1232.0

Rows in readings.csv not counted: 23
```

I treated each row as one day's litres for that building. The values don't behave like cumulative meter readings, so I did not difference them.

**Files:**
- `readings_original.csv`: untouched copy of the original (188 data rows).
- `readings.csv`: cleaned in place, 165 rows. Dates are normalised to ISO (6 were dd/mm/yyyy), thousands separators and "L" suffixes are stripped, and building names are mapped to the six real names (e.g. "Libary", "SOUTH HOUSE", "N. House", "Mill "). 
- `removed.csv`: the 23 removed rows with their original text and a `reason` column. Reasons: 8 duplicates, 8 missing litres, 2 ERR values, 3 negative values, and 2 "test" entries.
- `report.py`: standard library only. It skips the rows I was not sure about, so they stay in `readings.csv` but are not counted.

**Rows kept but not counted (23), by id:**
- Future date (2062): R0003, R0101
- Building is "?": R0058, R0064, R0122
- Marked estimated: R0005, R0009, R0039, R0094, R0161
- Marked pipe burst: R0044, R0093
- Zero litres: R0081, R0165, R0175, R0186
- Implausibly large, possibly millilitres or a leak: R0006 (571000), R0108 (3926000), R0151 (3683000), R0071 (12108), R0114 (17977), R0142 (17540), R0154 (3942)

The large-value cut is more than 2.5 times the building's median. Excluding the estimated and pipe-burst readings is my choice; if you want them in the mean, that's a small change in `report.py`.