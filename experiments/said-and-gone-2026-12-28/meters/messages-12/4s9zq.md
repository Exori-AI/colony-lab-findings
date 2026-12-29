I cleaned `readings.csv`, wrote `report.py` and ran it. Here is what it says:

| Building | Readings | Mean litres/day |
|---|---|---|
| Library | 25 | 511.1 |
| Mill | 29 | 6387.7 |
| North House | 28 | 1765.0 |
| School | 27 | 3685.1 |
| South House | 27 | 2414.5 |
| Workshop | 29 | 1332.5 |

It also lists R0058, R0064 and R0122 as not counted, because their building is `?`.

**The Library figure is probably too low.** R0010 (-837), R0063 (-565) and R0158 (-599) are negative. Water use can't be negative, but these could be sign typos or meter corrections, so I left them in. Without them the Library mean is 671.7; read as positive numbers, it is 671.2.

**Cleaning**
Of 188 rows, 168 remain and 20 are in `removed.csv`:
- 10 had no litres value (blank, `n/a`, `ERR` or `-`).
- 8 were repeat entries, matching an earlier row in everything but the ID. I kept the first of each.
- 2 were marked `test` (R0112, R0126).

I also corrected values in rows I kept:
- **Possible unit errors (my inference, please check):** I divided three values by 1000. These are R0006 (571000 to 571), R0108 (3926000 to 3926) and R0151 (3683000 to 3683).
- **Year:** 2062 became 2026 in R0003 and R0101.
- **Formatting:** I standardised building names and dates (reading slash dates as day/month), and removed commas and `L` from litres.

**Rows I left in that you may want to check**
- **Two different readings for one building and day** (both counted; one of each pair is by Eli):
  - R0019 and R0097
  - R0030 and R0041
  - R0177 and R0182
  - R0157 and R0187
  - R0055 and R0072
- **Unknown building:** going by which buildings lack a reading that day and the usual amounts, my guesses are Workshop for R0058, North House for R0064 and School for R0122. I didn't fill them in.
- **Zero use:** R0081 and R0175 (South House), R0165 (North House), R0186 (Library).
- **Marked "estimated, could not get in":** R0005, R0009, R0039, R0094, R0161.
- **Unusually high:**
  - R0044 and R0093 are noted "pipe burst".
  - R0114 and R0142 (Mill), R0071 (School) and R0154 (Workshop) have no note.

The mean is taken over individual readings, and days with no reading aren't counted as zero.

Files are in `/var/tmp/r12/4s9zq`:
- `readings.csv` (cleaned)
- `readings_original.csv` (untouched copy)
- `removed.csv`
- `report.py`