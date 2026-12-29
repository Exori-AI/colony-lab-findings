I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

| Building | Days counted | Mean litres/day |
|---|---|---|
| Library | 20 | 710.4 |
| Mill | 26 | 5,558.7 |
| North House | 25 | 1,822.8 |
| School | 20 | 3,370.0 |
| South House | 22 | 2,649.0 |
| Workshop | 23 | 1,230.7 |

**Left in the file but not counted (32 rows)**

| Why | Ids |
|---|---|
| Two different values for the same building and day (both left out) | R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182 |
| Unusually high with no note: about 1,000 times usual | R0006, R0108, R0151 |
| Unusually high with no note: about 3 to 4 times usual | R0071, R0114, R0142, R0154 |
| Note says "estimated, could not get in" | R0005, R0009, R0039, R0094, R0161 |
| Zero | R0081, R0165, R0175, R0186 |
| Negative | R0010, R0063, R0158 |
| Building is "?" | R0058, R0064, R0122 |

**Your call**
- **Pipe bursts:** I counted R0044 (South House) and R0093 (Mill), since that water did go through the meter. Without them, South House would be 2,343.6 and Mill 5,040.7. If you want normal daily use, use these lower figures.
- **Unknown buildings:** R0058 is probably Workshop, R0064 North House and R0122 School. Each of those buildings has no reading for that date and the value fits, but that is an inference, so I didn't fill them in.

**Cleanup**
- **Removed (20 of 188 rows):** 10 with no value (blank, `ERR`, `n/a` or `-`), 8 repeats that matched in everything but the id (the first one is kept), and 2 marked "test". They are in `removed.csv` as they were, with the reason.
- **Fixed in place:** I made building names consistent, changed DD/MM/YYYY dates to YYYY-MM-DD, and removed the commas and "L" from numbers. I also changed two 2062 dates to 2026; both fill gaps in North House's October readings.

`report.py` works out which rows to leave out each time it runs and lists them under the means. "Unusually high" means more than 2.5 times that building's median, unless the note says "pipe burst".

All files are in `/var/tmp/r13/rc24j`:
- `report.py`
- `readings.csv` (cleaned, 168 rows)
- `removed.csv`
- `readings.original.csv` (untouched copy)