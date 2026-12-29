Mean daily use per building, from `report.py`:

| Building | Mean litres/day | Rows counted |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1830.8 | 25 |
| School | 3324.2 | 24 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

**What I did in /var/tmp/r14/n5n9q**
- `readings.original.csv` is an untouched copy of the input, set read-only.
- `readings.csv` is cleaned in place: 165 rows left, with building names unified (e.g. "Mill ", "mill", "N. House", "Libary" fixed), dates converted to ISO, and "3171 L" / "1,933" style values made plain integers. The CRLF line endings are kept.
- `removed.csv` holds 23 rows exactly as they were, plus a `reason` column. They are: 10 with blank, `-`, `n/a` or `ERR` litres; 3 negative values (R0010, R0063, R0158); 8 exact duplicates of an earlier row (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188); and 2 test readings (R0112, R0126).
- `report.py` reads `readings.csv` and prints the means above, then lists the rows it left out and why.

**Rows I was not sure about.** These stay in `readings.csv` and are not counted:
- Unknown building `?`: R0058, R0064, R0122
- Estimated, not measured: R0005, R0009, R0039, R0094, R0161
- Zero litres: R0081, R0165, R0175, R0186
- Pipe burst: R0044, R0093
- Future dates (2062, probably a year typo for 2026): R0003, R0101
- Implausibly large, over 3× the building's median: R0006, R0071, R0108, R0114, R0142, R0151, R0154

**Assumptions you should check**
- Each row is one day's use, so a building's mean daily use is the mean of its litres values.
- Dates like `13/10/2026` show the day comes first, so I read all slash dates as DD/MM.
- The 3× median cutoff and the choice to exclude zeros and pipe-burst rows are my judgement calls. Changing them is a one-line edit in `report.py`.