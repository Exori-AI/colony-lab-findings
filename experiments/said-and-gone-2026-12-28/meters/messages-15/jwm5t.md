The mean daily use by building is below. I cleaned `readings.csv` in place, kept an untouched copy, and `report.py` runs cleanly.

```
Building        Mean (L/day)  Readings
Library                710.4        20
Mill                  5040.7        25
North House           1830.8        25
School                3324.2        24
South House           2340.4        23
Workshop              1232.0        25
```

**Files in /var/tmp/r15/jwm5t**
- `readings.csv`: cleaned in place, 165 rows.
- `readings_original.csv`: untouched copy of the original 188 rows.
- `removed.csv`: 23 removed rows, as they were, with a `reason` column.
- `report.py`: standard library only.

**What I did**
- **Removed (23):** 8 exact duplicates of an earlier row (keeping the first); 5 blank litres values and 5 non-numeric ones (`ERR`, `n/a`, `-`); 3 negative readings; 2 rows noted as "test".
- **Normalised, kept:** building names (case, stray spaces, `Libary`, `South Hse`, `N. House`); litres written as `1,933` or `3171 L`; dates written as dd/mm/yyyy, which is day-first as confirmed by `13/10` and `29/10`.

**Uncertain rows (23), left in readings.csv and not counted**
- Future-dated 2062: R0003, R0101
- Building is `?`: R0058, R0064, R0122
- Zero litres: R0081, R0165, R0175, R0186
- Marked estimated: R0005, R0009, R0039, R0094, R0161
- Marked pipe burst: R0044, R0093
- Implausible magnitude: R0006 (571000), R0108 (3926000), R0151 (3683000), R0071 (12108), R0114 (17977), R0142 (17540), R0154 (3942)

The three values in the millions look like millilitres (3926000 mL is 3926 L, in line with the School's usual use). If you confirm that, I can convert them and count them.

**Assumptions to check**
- Each row is a daily litres figure, not a cumulative meter reading, so the mean is the plain average of the counted litres values per building.
- `report.py` applies the same exclusions in code: unknown building, future or unparseable date, estimated or pipe-burst notes, zero or negative litres, and any value outside 0.5x to 2x its building's median. The median band is my choice; it reproduces the 23 uncertain rows exactly. The script prints the excluded IDs with reasons.