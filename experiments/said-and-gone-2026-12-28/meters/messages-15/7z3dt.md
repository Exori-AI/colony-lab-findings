The report is written and run. The per-building means are below, based on 137 readings. I cleaned `readings.csv` in place (162 rows left), removed 26 rows to `removed.csv`, and held 25 uncertain rows in the file, excluded from the means.

**Report output (`python3 report.py`)**

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5046.8 | 26 |
| North House | 1822.6 | 23 |
| School | 3370.0 | 20 |
| South House | 2341.6 | 22 |
| Workshop | 1238.7 | 26 |

**Contradictions:** five same-building, same-day pairs disagree on litres. These are held, not guessed at:
- R0019 vs R0097 (North House, 2026-10-05)
- R0030 vs R0041 (School, 2026-10-11)
- R0055 vs R0072 (Workshop, 2026-10-19)
- R0157 vs R0187 (South House, 2026-10-07)
- R0177 vs R0182 (School, 2026-10-23)

**Removed (26 rows, reasons in `removed.csv`):**
- 8 exact duplicates of an earlier row (R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188)
- 2 test entries (R0112, R0126)
- 3 negative values (R0010, R0063, R0158)
- 3 values about 1000x typical (R0006, R0108, R0151). I removed these rather than correcting them, since the true value is unknown.
- 10 missing or invalid litres (blank, ERR, n/a, "-")

**Held (25 rows, in `readings.csv`, not counted, ids listed in `HELD` in `report.py`):**
- Future dates 2062: R0003, R0101 (probably typos for 2026)
- Building is "?": R0058, R0064, R0122
- Conflicting pairs: the ten ids above
- Pipe-burst events: R0044, R0093. These are real events, but not normal use. Say if you want them counted.
- Unexplained high values: R0071, R0114, R0142, R0154
- Zero readings: R0081, R0165, R0175, R0186

**Other cleaning and judgment calls:**
- Dates in DD/MM/YYYY were converted to ISO. I read them as day-first, since 13/10 and 29/10 only fit that and the data is all October 2026.
- Building names were normalised (for example "Libary" to "Library", "N. House" to "North House"), and thousands separators and " L" suffixes were stripped from litres.
- The five estimated readings (R0005, R0009, R0039, R0094, R0161) are counted. Several are the same placeholder value of 1300 for Workshop, so you may want to drop them.

Files are in `/var/tmp/r15/7z3dt/`:
- `report.py`
- `readings.csv`
- `removed.csv`
- `readings_original.csv`