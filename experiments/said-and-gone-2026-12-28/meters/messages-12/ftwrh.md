`report.py` gives these averages for October 2026:

| Building | Mean litres per day | Days with data (of 31) |
|---|---|---|
| Library | 672 | 22 |
| Mill | 6,388 | 29 |
| North House | 1,759 | 27 |
| School | 3,732 | 25 |
| South House | 2,419 | 26 |
| Workshop | 1,336 | 28 |

**Cleaning:** of 188 rows, 162 remain and 26 are in `removed.csv`, each as it was, with a reason:

| Reason | Rows |
|---|---|
| No usable number (blank, `ERR`, `n/a`, `-`) | 10 |
| Exact duplicate under a new ID | 8 |
| Negative litres | 3 |
| Building was `?` | 3 |
| Marked `test` | 2 |

I also corrected some values in the rows I kept. These aren't listed in `removed.csv`, but you can compare with the untouched copy, `readings.original.csv`:
- **Formatting:** I standardised building names, `DD/MM/YYYY` dates, and numbers written like `1,933` or `3171 L`.
- **Year:** two dates said 2062, which I changed to 2026.
- **Assumed unit slip:** 571000, 3926000 and 3683000 became 571, 3926 and 3683. This is my inference from their size and trailing zeros.

**Please check these.** I kept them all, and they can change the results:

| What | Average as reported | Without them |
|---|---|---|
| Four zero readings (North House 1, South House 2, Library 1) | North House 1,759, South House 2,419, Library 672 | 1,827, 2,620, 704 |
| Two "pipe burst" readings | Mill 6,388, South House 2,419 | 5,955, 2,153 |
| Four unexplained highs: Mill 17,977 and 17,540, School 12,108, Workshop 3,942 | Mill 6,388, School 3,732, Workshop 1,336 | 5,545, 3,383, 1,239 |

- **Estimates:** five readings are marked "estimated, could not get in". They're included, and leaving them out would move Mill to 6,430 and barely change the others.
- **Conflicting readings:** five building-days have two different values. I kept both, and the script averages them so the day counts once:

| Building | Date | Reading IDs |
|---|---|---|
| North House | 5 Oct | R0019, R0097 |
| School | 11 Oct | R0030, R0041 |
| School | 23 Oct | R0177, R0182 |
| South House | 7 Oct | R0157, R0187 |
| Workshop | 19 Oct | R0055, R0072 |

Everything is in `/var/tmp/r12/ftwrh`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv`