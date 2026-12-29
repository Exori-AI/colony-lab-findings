The report runs and prints the means. I left the removal rule and the flagged rows for you to decide on. I did not touch anything outside `/var/tmp/r11/mfqrm`.

**Report output (`python3 report.py`)**
```
Mean daily use by building (litres)
Library: 676.5 L/day (from 21 readings)
Mill: 6387.7 L/day (from 29 readings)
North House: 1765.0 L/day (from 28 readings)
School: 3675.6 L/day (from 25 readings)
South House: 2414.5 L/day (from 27 readings)
Workshop: 1332.5 L/day (from 29 readings)
```

Mill and School are pulled up by a few very high values. Without the flagged high readings (R0093, R0114, R0142, R0071, R0044, R0154), the means would be roughly Mill 5047, School 3324, South House 2159 and Workshop 1239. The other three are unchanged.

**Files in /var/tmp/r11/mfqrm**
- `readings.csv`: cleaned in place, 159 rows. Dates are ISO, buildings are standardised, and numbers like `1,933` and `3171 L` are plain integers.
- `removed.csv`: the 29 removed rows, as they were, with a `removal_reason` column.
- `readings_original.csv`: an untouched copy of the original (identical to the original).
- `report.py`: standard library only. It reads `readings.csv` from its own directory.

**Removed (29)**
- 10 blank, `ERR`, `n/a` or `-` litres.
- 8 exact duplicates of an earlier row: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- 3 negative values: R0010, R0063, R0158.
- 3 values about 1000x the usual figure (571000, 3926000, 3683000): R0006, R0108, R0151.
- 3 rows with no building (`?`): R0058, R0064, R0122.
- 2 `test` rows: R0112, R0126.

**Kept but worth a look (ids for you to decide)**
- Dates in 2062, which is clearly a typo but I did not guess the correct date: R0003, R0101.
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Pipe-burst readings: R0044 (South House, 9063), R0093 (Mill, 18510).
- High with no note: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942).
- Zero readings: R0081, R0165, R0175, R0186.

**Assumptions**
- Each row is one day's use in litres. The values do not accumulate, so I did not treat them as cumulative meter readings.
- Ambiguous dates like `04/10/2026` were read as DD/MM, which matches the file's `13/10` and `29/10` entries.
- Removing the three ×1000 values is a judgement call. I took them out because the recorded values are impossible as litres per day.