I cleaned `readings.csv` and wrote `report.py`. The **Library and School means in its main column are badly inflated** by three readings I left in because I wasn't sure they should be removed.

| Building | Readings | Mean L/day | Without implausible readings |
|---|---|---|---|
| Library | 22 | 26600.3 | 676.5 |
| Mill | 29 | 6387.7 | 6387.7 |
| North House | 28 | 1765.0 | 1765.0 |
| School | 27 | 285218.1 | 3675.6 |
| South House | 27 | 2414.5 | 2414.5 |
| Workshop | 29 | 1332.5 | 1332.5 |

The report also lists those three readings and says that R0058, R0064 and R0122 are not counted because their building is `?`.

**Cleaning**

Of 188 rows, 165 remain and 23 are in `removed.csv`, as they were, with a reason:
- **No usable reading (10):** blank, `ERR`, `n/a` or `-`.
- **Repeat entries (8):** same building, date, litres, reader and note; I kept the first of each.
- **Negative litres (3):** R0010, R0063, R0158.
- **Marked "test" (2):** R0112, R0126.

In the rows I kept, I fixed building spellings, changed the dates to one format (reading `01/10/2026` as 1 October), changed the year 2062 to 2026, and removed commas and `L` from litre values.

**Left in for you to check**
- **About 1000 times too big:** R0006 (Library, 571000), R0108 (School, 3926000), R0151 (School, 3683000). They may be 571, 3926 and 3683 typed wrongly or in millilitres. If so, the Library mean is about 672 and the School mean about 3685.
- **Building unknown:** R0058, R0064, R0122.
- **Unusually high:**
  - R0044 and R0093 are noted "pipe burst".
  - R0114, R0142 (both Mill), R0071 (School) and R0154 (Workshop) have no note.
  - Without R0093, R0114 and R0142, the Mill mean would be about 5047.
- **Zero litres:** R0081, R0165, R0175, R0186.
- **Estimated, not actually read:** R0005, R0009, R0039, R0094, R0161.
- **Two different values for the same building and day:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182. Both rows of each pair count towards the mean.

All files are in `/var/tmp/r12/fh6nb`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy)