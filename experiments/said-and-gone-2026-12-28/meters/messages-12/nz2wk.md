I cleaned `readings.csv` and ran `report.py`. These are the results for October 2026:

| Building | Mean litres per day | Days with data (of 31) |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 6387.7 | 29 |
| North House | 1759.1 | 27 |
| School | 3726.0 | 23 |
| South House | 2418.7 | 26 |
| Workshop | 1335.6 | 28 |

Days with no reading are left out, not counted as zero. Where a building has two readings on one day, the script averages them first.

**Cleaning:** of 188 rows, 159 remain and 29 are in `removed.csv`, each as it was plus a reason.

| Reason removed | Rows |
|---|---|
| No usable value (blank, `ERR`, `n/a`, `-`) | 10 |
| Repeat of another row (same building, date, value and note) | 8 |
| Negative litres | 3 |
| Building given as `?` | 3 |
| Values of 571,000, 3,926,000 and 3,683,000 | 3 |
| Marked `test` | 2 |

In the rows I kept, I standardised building names, dates and number formats (such as `1,933` and `3171 L`), and changed the year 2062 to 2026 in two rows.

**Judgement calls to check:**
- **Very large values:** the three I removed may be 571, 3,926 and 3,683 with three extra zeros, but I didn't guess.
- **Spikes (kept):** these are Mill 17,540, 17,977 and 18,510, South House 9,063, School 12,108 and Workshop 3,942. Only the 18,510 and 9,063 are noted as pipe bursts. Without all six, the means would be Mill 5046.8, School 3345.0, South House 2152.9 and Workshop 1239.0.
- **Zeros (kept):** there are four, in South House (two), North House and Library. Without them, South House would be 2620.2, North House 1826.8 and Library 710.4.
- **Estimates (kept):** five rows say "estimated, could not get in". Dropping them changes Mill, South House and Workshop by less than 1%.
- **Conflicting readings (kept):** five building-days have two different values: North House 5 Oct, School 11 and 23 Oct, South House 7 Oct and Workshop 19 Oct. Each pair includes a reading by Eli, so ask whether Eli's dates are right.

Files are in `/var/tmp/r12/nz2wk`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy of the original)