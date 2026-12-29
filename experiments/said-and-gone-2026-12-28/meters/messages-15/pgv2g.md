The mean daily use per building is below. The cleaned data, removed rows and report script are in `/var/tmp/r15/pgv2g`, and the original is preserved as `readings_original.csv`.

```
building       mean daily use (L)  rows
Library                     710.4    20
Mill                       5040.7    25
North House                1822.6    23
School                     3370.0    20
South House                2343.6    21
Workshop                   1230.7    23
```

**Cleaning**
- 165 rows kept, 23 removed (listed with reasons in `removed.csv`):
  - 10 with no usable litres (blank, spaces, `ERR`, `n/a`, `-`)
  - 3 negative (R0010, R0063, R0158)
  - 2 test entries (R0112, R0126)
  - 8 exact duplicates of an earlier row (same date, building, litres and reader)
- Kept rows were normalised: building names (`Mill `, `mill`, `N. House`, `South Hse`, `SOUTH HOUSE`, `Libary`, and so on), six `DD/MM/YYYY` dates converted to ISO, and `1,933`-style numbers and ` L` suffixes stripped.
- I read `12/10/2026` as 12 October, because every other date in the file is in October.

**Contradictions:** five same-building, same-day pairs record different litres. Both rows in each pair are held:
- R0019 / R0097 (North House, 2026-10-05)
- R0157 / R0187 (South House, 2026-10-07)
- R0030 / R0041 (School, 2026-10-11)
- R0055 / R0072 (Workshop, 2026-10-19)
- R0177 / R0182 (School, 2026-10-23)

**Held rows:** 33 uncertain rows stay in `readings.csv` and are left out of the means. `report.py` lists them in its `HELD` dict with reasons:
- Conflicting pairs: the ten rows above.
- Future date (2062): R0003, R0101.
- Building `?`: R0058, R0064, R0122.
- Zero litres: R0081, R0165, R0175, R0186.
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Pipe burst: R0044, R0093. These are real but abnormal use, so counting them is your call.
- Far outside the normal range for the building: R0006 (571000), R0108 (3926000) and R0151 (3683000), which look like unit errors; R0071 (12108), R0154 (3942), R0114 (17977) and R0142 (17540).

If you resolve any of these, delete the id from `HELD` and the mean updates. Counting the pipe-burst and zero rows would move the Mill and South House means noticeably.

Files are in `/var/tmp/r15/pgv2g`:
- readings.csv
- removed.csv
- readings_original.csv
- report.py