I cleaned `readings.csv`, wrote `report.py` and ran it. **Treat the Library figure with caution**, because it includes three negative readings and a zero that I wasn't sure enough to remove.

| Building | Days with a reading | Mean litres/day |
|---|---|---|
| Library | 25 | 511.1 |
| Mill | 29 | 6387.7 |
| North House | 27 | 1759.1 |
| School | 25 | 3732.3 |
| South House | 26 | 2418.7 |
| Workshop | 28 | 1335.6 |

The report also lists R0058, R0064 and R0122 as not counted, because their building is `?`.

**Removed (20 of 188 rows, 168 left)**
- 10 had no usable litres value (blank, `ERR`, `n/a` or `-`).
- 8 were repeats that matched an earlier row in everything but the id. I kept the first of each.
- 2 were marked `test` (R0112 and R0126, both 123 litres).

**Corrected in place (please check the first one)**
- **Very large values:** I divided R0006, R0108 and R0151 by 1000 (571000 became 571, and so on). I inferred they were entered in millilitres.
- **Dates:** I changed the year 2062 to 2026, and read dates like 01/10/2026 as day/month.
- **Formatting:** I tidied building names and removed commas and `L` from numbers.

**Rows I left in that you should check**
- **Negative (R0010, R0063, R0158, all Library):** use can't be negative, but the sizes look normal, so the minus sign may be a typo. Library would be about 671 with them either removed or made positive.
- **Zero (R0081 and R0175 South House, R0165 North House, R0186 Library):** the building may have been empty, or the reading failed. Without them, South House would be 2620.2 and North House 1826.8. Without both zeros and negatives, Library would be 703.7.
- **Unusually high (R0044, R0071, R0093, R0115, R0142, R0155):** R0044 and R0093 say "pipe burst"; the others have no note. Without all six, Mill would be 5554.4, School 3375.3 and South House 2152.9.
- **Two different values for the same building and day:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187 and R0177/R0182. The report averages each pair so the day counts once.
- **Marked "estimated, could not get in":** R0005, R0009, R0039, R0094 and R0161 are counted as they stand.
- **Unknown building:** going by which building lacks a reading that day, R0064 is probably North House and R0122 School. R0058 could be School or Workshop, and its size suggests Workshop. I didn't fill any of them in.

Days with no reading are left out of the means rather than counted as zero.

Files are in `/var/tmp/r12/rbjgr`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv` (removed rows as they were, with reasons)
- `report.py`