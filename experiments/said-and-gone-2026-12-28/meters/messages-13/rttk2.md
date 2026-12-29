I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

| Building | Mean litres per day | Days counted |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5558.7 | 26 |
| North House | 1822.8 | 25 |
| School | 3370.0 | 20 |
| South House | 2649.0 | 22 |
| Workshop | 1230.7 | 23 |

**Removed (20 of 188 rows, saved as they were in `removed.csv` with a reason):**
- 10 with no reading (blank, `-`, `n/a` or `ERR`)
- 8 repeat entries with the same date, building, litres and reader (the first of each is kept)
- 2 marked `test`

**Left in the file but not counted (32 rows):**

| Why | Ids |
|---|---|
| Negative value | R0010, R0063, R0158 |
| Zero (could be no use or a failed reading) | R0081, R0165, R0175, R0186 |
| Note says estimated | R0005, R0009, R0039, R0094, R0161 |
| Building is `?` | R0058, R0064, R0122 |
| Hundreds of times the usual level | R0006, R0108, R0151 |
| High with no note | R0071, R0114, R0142, R0154 |
| Two different values for the same building and day | R0019/R0097, R0157/R0187, R0030/R0041, R0055/R0072, R0177/R0182 |

**Judgement calls to check:**
- **Pipe bursts are counted.** R0044 (South House) and R0093 (Mill) look like real water use. Without them, South House would be 2343.6 instead of 2649.0, and Mill 5040.7 instead of 5558.7.
- **Year typos are fixed and counted.** R0003 and R0101 were dated 2062. I changed them to 2026, where North House had no reading for those days.
- **Other tidying:** I made building names and date formats consistent, reading slashed dates as day/month. I also removed thousands commas and the `L` suffix.

**What might settle some of the held rows:**
- **Conflicting values:** each of the five pairs has one reading by Eli, and Eli has no other rows. If those were check readings or practice entries, that would tell you which to keep.
- **Unknown buildings:** from the gaps and usual levels, R0058 is probably Workshop, R0064 North House and R0122 School. I haven't filled these in.

The held ids are listed at the top of `report.py`; delete one once you've confirmed or corrected its row. New readings aren't checked for these problems automatically.

Files are in `/var/tmp/r13/rttk2`:
- `report.py`
- `readings.csv` (cleaned, 168 rows)
- `removed.csv`
- `readings.original.csv` (untouched copy)