I cleaned `readings.csv`, wrote `report.py` and ran it. It reports:

| Building | Mean litres/day | Days counted | With doubtful rows counted |
|---|---|---|---|
| Library | 710.4 | 20 | 676.5 |
| Mill | 5040.7 | 25 | 6387.7 |
| North House | 1822.8 | 25 | 1765.0 |
| School | 3370.0 | 20 | 3675.6 |
| South House | 2343.6 | 21 | 2414.5 |
| Workshop | 1230.7 | 23 | 1332.5 |

The last column is my own comparison, not part of the script's output. It counts the doubtful rows below, except the unknown-building rows and the three values in the hundreds of thousands or more.

**Removed (23 of 188 rows, saved with reasons in `removed.csv`)**
- **No reading (blank, `ERR`, `n/a`, `-`):** 10 rows.
- **Duplicates:** 8 rows with the same date, building, litres, reader and note as an earlier row.
- **Negative values:** 3 rows.
- **Marked "test":** 2 rows.

**Left in the file but not counted (31 rows). Please check these:**

| Why it's doubtful | IDs |
|---|---|
| About 1000 times too big, possibly a unit error | R0006, R0108, R0151 |
| About 3 to 4 times the building's usual figure, no note | R0071, R0114, R0142, R0154 |
| Noted "pipe burst" (may be real water use) | R0044, R0093 |
| Noted as estimated, not read | R0005, R0009, R0039, R0094, R0161 |
| Zero use | R0081, R0165, R0175, R0186 |
| Two different figures for the same building and day | R0019/R0097, R0030/R0041, R0177/R0182, R0157/R0187, R0055/R0072 |
| Building is `?` | R0058, R0064, R0122 |

- **Same-day conflicts:** each pair has one row read by Eli, and those are Eli's only five rows. If Eli was doing check readings, that may tell you which figure to keep.
- **Unknown buildings:** going by missing dates and typical use, R0058 looks like Workshop, R0064 like North House and R0122 like School. That is a guess, so I left them as `?`.

**Other changes made in `readings.csv`**
- Building names are now spelled one way (for example `Libary`, `N. House`, `South Hse`).
- Dates written as day/month/year are now year-month-day.
- The year 2062 on R0003 and R0101 is corrected to 2026.
- Commas and the `L` suffix are stripped from litre values.

`report.py` decides what to skip by rules, not by a list of IDs. "Unusually high" means more than 2.5 times the building's median. If you confirm a row is good but it still matches a rule, the script needs changing to count it.

Files are in `/var/tmp/r13/mqrtt`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy)