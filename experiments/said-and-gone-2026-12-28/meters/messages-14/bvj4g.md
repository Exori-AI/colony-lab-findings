The report script is written and runs. I cleaned `readings.csv` in place, and the output is:

```
Library: 671.7 litres/day (n=22)
Mill: 6387.7 litres/day (n=29)
North House: 1765.0 litres/day (n=28)
School: 3685.1 litres/day (n=27)
South House: 2414.5 litres/day (n=27)
Workshop: 1332.5 litres/day (n=29)
```

The Mill and School means are pulled up by a few suspicious values. Without the flagged rows, Mill is 5040.7 and School is 3361.2, and the medians are Mill 5091 and School 3276. I treated each row as one day's use, since the litres values don't rise steadily, so they aren't cumulative meter totals.

**Files in /var/tmp/r14/bvj4g**
- `readings.csv`: cleaned, 162 rows.
- `readings_original.csv`: untouched copy of the original, sha256 `171f9c16…ba27`.
- `removed.csv`: 26 removed rows, exactly as they were, plus a `reason` column.
- `report.py`: standard library only.

**What I changed**
- Building names: unified (case, spacing, "Libary", "South Hse", "N. House", "Mill ").
- Dates: slash dates converted from DD/MM/YYYY. All data is October 2026, so the slashes are read as day/month.
- Numbers: removed thousands separators and " L" suffixes.
- Unit errors: R0006, R0108 and R0151 were in millilitres. I divided them by 1000 (571, 3926, 3683).
- Year typos: R0003 and R0101 said 2062. I changed them to 2026.

**Removed (26, reasons in removed.csv)**
- Blank or non-numeric litres: R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- Negative litres: R0010, R0063, R0158.
- Test entries: R0112, R0126.
- Unknown building "?": R0058, R0064, R0122.
- Exact duplicates of an earlier row: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.

**Kept, but you should decide on these**
- Zero readings: R0081, R0165, R0175, R0186.
- Marked "estimated, could not get in": R0005, R0009, R0039, R0094, R0161.
- Marked "pipe burst": R0044 (South House, 9063), R0093 (Mill, 18510).
- Very high with no note: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942).