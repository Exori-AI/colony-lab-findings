I cleaned `readings.csv`, wrote `report.py` and ran it. These are the mean daily figures:

| Building | Days counted | Mean litres/day |
|---|---|---|
| Library | 20 | 710.4 |
| Mill | 26 | 5,558.7 |
| North House | 25 | 1,822.8 |
| School | 20 | 3,370.0 |
| South House | 22 | 2,649.0 |
| Workshop | 23 | 1,230.7 |

**Rows left in the file but not counted (32)**

| Reason | IDs |
|---|---|
| Two different readings for the same building and day | R0019/R0097, R0030/R0041, R0177/R0182, R0157/R0187, R0055/R0072 |
| Far above the building's usual level, with no note (some look like 1,000 times too big) | R0006, R0071, R0108, R0114, R0142, R0151, R0154 |
| Marked as estimated | R0005, R0009, R0039, R0094, R0161 |
| Zero | R0081, R0165, R0175, R0186 |
| Negative | R0010, R0063, R0158 |
| Building is `?` | R0058, R0064, R0122 |

**Decisions for you**
- **Pipe bursts:** I counted R0044 (South House) and R0093 (Mill) because that water was presumably used. Without them, South House would be 2,343.6 and Mill 5,040.7.
- **Eli's readings:** each of the five same-day clashes is between a reading by Eli and one by someone else. If you know whether Eli's were check readings or mistakes, you can settle all five.
- **Unknown buildings:** from the missing days and usual levels, my guess is that R0058 is Workshop, R0064 is North House and R0122 is School. I haven't filled these in.

**What changed in the file**
- **Removed (20 of 188 rows):** 8 repeat entries, 10 with no reading and 2 marked `test`. They are in `removed.csv` as they were, each with its reason.
- **Corrected in place:** I standardised building names, dates (reading the slash dates as day/month) and litre values such as `1,933` or `3171 L`.
- **Year typos:** R0003 and R0101 were dated 2062. I changed them to 2026, where each fills a missing North House day, and they are counted.

`report.py` works out which rows to skip each time it runs. "Far above usual" means more than twice the building's median, unless the note says `pipe burst`.

Everything is in `/var/tmp/r13/zxgm5`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy)