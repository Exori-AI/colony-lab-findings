The report runs. Mean daily use per building, from the cleaned file:

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 5,954.8 | 28 |
| North House | 1,765.0 | 28 |
| School | 3,675.6 | 25 |
| South House | 2,158.8 | 26 |
| Workshop | 1,332.5 | 29 |

This assumes each row is one day's use in litres for its building.

**Files in /var/tmp/r14/cddhc**
- `report.py`: standard library only, reads `readings.csv` from its own directory.
- `readings.csv`: cleaned in place, 157 rows. Dates are ISO, building names are normalised, and "1,933" / "3171 L" are now plain integers.
- `removed.csv`: the 31 removed rows, exactly as they were, with a `reason` column.
- `readings_original.csv`: untouched copy of the original, set read-only.

**Removed (31)**
- Duplicates of an earlier row (8): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- Missing or non-numeric litres (8): R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179. These include `ERR`, `n/a`, `-` and blanks.
- Negative (3): R0010, R0063, R0158.
- Building unknown (`?`) (3): R0058, R0064, R0122.
- Test entries (2): R0112, R0126.
- About 1000x normal, probably millilitres (3): R0006, R0108, R0151. Dividing by 1000 would give 571, 3926 and 3683 litres, which look plausible. I did not apply that, so these are out of the means.
- Pipe burst noted (2): R0044, R0093. I treated these as abnormal leaks rather than typical use.

**Kept but unsure (please decide)**
- Dates in 2062, probably typos for 2026: R0003, R0101. The date does not affect the means.
- Zero readings: R0081, R0165, R0175, R0186. These could be vacant days or failed reads.
- Estimated readings ("could not get in"): R0005, R0009, R0039, R0094, R0161.
- Unexplained high values, about 3x the building's typical reading: R0071 (School 12108), R0114 (Mill 17977), R0142 (Mill 17540), R0154 (Workshop 3942). If these are errors, excluding them would change the means to roughly Mill 5,047, School 3,324 and Workshop 1,239.

Dates written as DD/MM/YYYY were read as day first, which fits every other row being in October 2026.