I wrote `report.py`, cleaned `readings.csv` in place, and ran the report. All files are in `/var/tmp/r11/25jrp`.

**Report output** (`python3 report.py`):

```
Building       Readings   Mean litres/day
Library              21             676.5
Mill                 28            5954.8
North House          28            1765.0
School               25            3675.6
South House          26            2158.8
Workshop             29            1332.5

Left out: 3 row(s) with no known building, 0 row(s) with an unreadable litres value.
```

I treated each row's `litres` value as that building's daily use for the reading. The values fluctuate rather than rising, so they don't look like cumulative meter totals.

**What I changed**
- `readings_original.csv` is an untouched copy of the input.
- `readings.csv` is now 160 rows. Building names are normalised (for example `mill`, `Mill `, `N. House`, `Libary`). Dates in six DD/MM/YYYY rows are converted to ISO, which keeps them in October. Litres values lose their ` L` suffixes and thousands commas.
- `removed.csv` has the 28 removed rows, byte-for-byte as they were, with a `removal_reason` column. Removals were:
  - 8 exact duplicates (for example R0028 of R0008, R0188 of R0024).
  - 2 test entries (R0112, R0126).
  - 2 pipe bursts (R0044, R0093). I took these out as abnormal leaks, not typical use. Say if you want them back.
  - 3 values about 1000x normal, probably millilitres (R0006, R0108, R0151). I removed them rather than dividing by 1000. Dividing would restore them if you confirm the unit.
  - 4 negative values, 4 blank values, 2 `ERR` and 2 `n/a` values.

**Kept, but you should decide on these**
- **Unknown building** (excluded from the report): R0058, R0064, R0122.
- **Zero litres**: R0081, R0165, R0175, R0186.
- **Year 2062** (probably a typo for 2026, left unchanged): R0003, R0101.
- **Estimated readings**: R0005, R0009, R0039, R0094, R0161.
- **Very high, not flagged as bursts**: R0114 and R0142 (Mill, about 17.5k), R0071 (School, 12108), R0154 (Workshop, 3942). These are 3.3 to 3.8 times their building's median and pull the means up. Without them, Mill would be about 5047, School about 3324 and Workshop about 1239.