I wrote `report.py`, cleaned `readings.csv` in place, and saved 26 removed rows to `removed.csv`. The untouched original is at `/var/tmp/r14/m2hn2/readings_original.csv`. The rows were removed for these reasons: 8 duplicates, 5 blank litres, 5 non-numeric (ERR, n/a, -), 3 negative, 3 with building "?", and 2 test rows. Dates were normalised to ISO, building names were unified, and "1,933"-style and "3171 L"-style values were parsed to integers.

Running `python3 /var/tmp/r14/m2hn2/report.py` gives:

```
Building       Readings  Mean litres/day
Library              22            671.7
Mill                 29           6387.7
North House          28           1765.0
School               27           3685.1
South House          27           2414.5
Workshop             29           1332.5
```

I treated each row's litres as one day's use, since the values don't rise over time and so aren't cumulative meter reads.

**Rows I kept but you should check** (they are in the cleaned file and in the means):
- **Converted from millilitres:** R0006, R0108, R0151. I divided these by 1000 (571000 → 571, 3926000 → 3926, 3683000 → 3683) because they match their buildings' normal range.
- **Zero litres:** R0081, R0165, R0175, R0186.
- **Estimated ("could not get in"):** R0005, R0009, R0039, R0094, R0161.
- **Pipe burst:** R0044, R0093.
- **Future date (2062), not corrected:** R0003, R0101. They may be 2026 typos.
- **Very high, unexplained:** R0071 (School, 12108), R0114 and R0142 (Mill, about 17,500–18,000), R0154 (Workshop, 3942).
- **Same building and date, different values:** R0019/R0097, R0030/R0041, R0177/R0182, R0157/R0187, R0055/R0072. I did not treat these as duplicates.

The Mill and School means are sensitive to the high values. Without the three Mill readings above 17,000 the Mill mean would be about 5,050, and without R0071 the School mean would be about 3,360.

Files are in `/var/tmp/r14/m2hn2`:
- report.py
- readings.csv
- removed.csv
- readings_original.csv