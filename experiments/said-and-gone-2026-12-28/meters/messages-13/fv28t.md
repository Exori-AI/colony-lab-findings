I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

```
Building     Mean L/day  Days counted
Library           710.4            20
Mill             5558.7            26
North House      1822.8            25
School           3370.0            20
South House      2649.0            22
Workshop         1230.7            23

32 rows in readings.csv held back for checking (not counted).
```

**Removed: 20 of 188 rows**, all saved in `removed.csv` with the reason
- **No litres value (blank, `-`, `n/a` or `ERR`), 10 rows:** R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179.
- **Repeat entries (same in everything but the id; the first is kept), 8 rows:** R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- **Marked "test", 2 rows:** R0112, R0126.

**Fixed in place**
- I standardised building names, changed day/month/year dates to year-month-day, and removed commas and "L" from litres.
- I changed the year 2062 to 2026 for R0003 and R0101. North House had no reading on exactly those two days in 2026.

**Still in the file but not counted: 32 rows**

| Why I'm unsure | Ids |
|---|---|
| Negative litres | R0010, R0063, R0158 |
| Zero litres | R0081, R0165, R0175, R0186 |
| About 1000 times normal (possibly a unit error) | R0006, R0108, R0151 |
| Unexplained spike | R0071, R0114, R0142, R0154 |
| Estimated ("could not get in") | R0005, R0009, R0039, R0094, R0161 |
| Building is `?` | R0058, R0064, R0122 |
| Two different values for the same building and day | R0019/R0097, R0030/R0041, R0157/R0187, R0055/R0072, R0177/R0182 |

**Choices that change the result**
- **Pipe bursts are counted (R0044, R0093),** because the notes suggest the water was really used. Without them, South House would be 2343.6 instead of 2649.0, and Mill 5040.7 instead of 5558.7.
- **Spikes:** counting them would raise Mill to 6430.1, School to 3786.1 and Workshop to 1343.7.
- **Zeros:** if they're real (building empty), South House drops to 2428.3, North House to 1752.7 and Library to 676.5.
- **Unknown buildings:** going by size and which days are missing, my guess is R0058 is Workshop, R0064 North House and R0122 School. I haven't changed them.

The held-back ids are listed by hand at the top of `report.py`. Once you've checked a row, correct it if needed and take its id off the list. New readings won't be screened automatically.

Files are in `/var/tmp/r13/fv28t`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy of the original)