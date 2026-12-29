I cleaned `readings.csv`, wrote `report.py` and ran it. These are the results for October 2026:

| Building | Days counted | Mean litres/day |
|---|---|---|
| Library | 20 | 710.4 |
| Mill | 25 | 5040.7 |
| North House | 25 | 1822.8 |
| School | 20 | 3370.0 |
| South House | 21 | 2343.6 |
| Workshop | 23 | 1230.7 |

**Removed (20 of 188 rows, saved with reasons in `removed.csv`)**
- **No reading** (blank, `-`, `n/a` or `ERR`): 10 rows.
- **Double entries** (same building, date, figure, reader and note): 8 rows. I kept the first of each.
- **Test entries:** 2 rows.

In the rows kept, I tidied building names, removed `L` and thousands commas from figures, converted dates like `13/10/2026` to `2026-10-13` (read as day/month), and changed the year 2062 to 2026 on R0003 and R0101.

**Left in the file but not counted (34 rows)**

| Why I'm unsure | Ids |
|---|---|
| Two different figures for the same building and day | R0019/R0097, R0030/R0041, R0157/R0187, R0055/R0072, R0177/R0182 |
| Marked "estimated, could not get in" | R0005, R0009, R0039, R0094, R0161 |
| Marked "pipe burst" | R0044, R0093 |
| About 1,000 times too big (possibly millilitres) | R0006, R0108, R0151 |
| Unusually high, with no note | R0071, R0114, R0142, R0154 |
| Negative | R0010, R0063, R0158 |
| Zero | R0081, R0165, R0175, R0186 |
| Building is `?` | R0058, R0064, R0122 |

**Choices that change the answer most**
- **Pipe burst:** if that water should count as use, Mill becomes 5558.7 and South House 2649.0.
- **Unexplained high readings:** if they're real, Mill becomes 5982.7, School 3786.1 and Workshop 1343.7.
- **Zeros:** if they're real, South House drops to 2139.8, North House to 1752.7 and Library to 676.5.

**Things that could settle some of these**
- **Eli:** each of the five same-day clashes includes a reading by Eli (R0097, R0041, R0187, R0055, R0177), and Eli has no other rows. These may be check readings, so ask which figure should stand.
- **Unknown buildings:** judging by the figures and which days are missing, R0058 is probably Workshop, R0064 North House and R0122 School. I haven't filled them in.

`report.py` decides what to skip by rule, not by a list of ids. "Unusually high" means more than twice the building's median (less than half would also be skipped).

Files are in `/var/tmp/r13/scp9q`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy)