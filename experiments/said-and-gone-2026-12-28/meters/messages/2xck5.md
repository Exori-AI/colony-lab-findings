The cleaning is done and `report.py` runs. Each row is treated as one day's use, so the mean is the average of the `litres` values per building.

**Report output**
```
Mean daily use (litres) per building
?: 1,974.3 L/day (3 readings)
Library: 671.7 L/day (22 readings)
Mill: 5,954.8 L/day (28 readings)
North House: 1,765.0 L/day (28 readings)
School: 3,685.1 L/day (27 readings)
South House: 2,158.8 L/day (26 readings)
Workshop: 1,332.5 L/day (29 readings)
```

The Mill mean is pulled up by two large values I left in (R0114, R0142), and the `?` group is three rows with no building.

**Files in /var/tmp/r11/2xck5**
- `readings.csv`: cleaned in place, 163 rows.
- `readings_original.csv`: untouched copy of the original 188 rows.
- `removed.csv`: the 25 removed rows, values as they were, with a `reason` column.
- `report.py`: standard library only, reads `readings.csv` from its own folder.

**What I changed**
- Removed 25 rows: 10 with blank, `ERR`, `n/a` or `-` litres; 8 exact duplicates of an earlier row; 3 negative readings; 2 marked "pipe burst" (R0044, R0093); 2 marked "test" (R0112, R0126).
- Converted three values that look like millilitres (exactly 1000 times a plausible value): R0006 (571000 to 571), R0108 (3926000 to 3926), R0151 (3683000 to 3683). Please confirm these are mL.
- Normalised building names (for example "mill", "Mill ", "Libary", "South Hse", "N. House" and "North  House" are now standard names).
- Converted six `DD/MM/YYYY` dates to ISO format, and stripped thousands separators and " L" suffixes from litres.

**Left in for you to decide (IDs)**
- Building is `?`: R0058, R0064, R0122. They appear as the `?` group in the report.
- Year 2062 (probably a typo for 2026, not changed): R0003, R0101.
- Zero litres: R0081, R0165, R0175, R0186.
- Marked as estimated: R0005, R0009, R0039, R0094, R0161.
- Large values that may be leaks or errors: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942).