I cleaned `readings.csv` and wrote `report.py`. This is what it prints:

| Building | Mean litres per day | Days with a reading (of 31) |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 6387.7 | 29 |
| North House | 1759.1 | 27 |
| School | 3726.0 | 23 |
| South House | 2418.7 | 26 |
| Workshop | 1335.6 | 28 |

Days without a usable reading are left out, not counted as zero.

**Cleaning**

Of 188 rows, 159 remain. I edited 26 of them: building spellings, day/month/year dates, the year 2062 changed to 2026, thousands commas and "L" suffixes.

I removed 29, all saved in `removed.csv` with the reason:

| Reason | Rows |
|---|---|
| No litres value (blank, `ERR`, `n/a`, `-`) | 10 |
| Repeat of another row (same date, building, litres, reader and note) | 8 |
| Building given as `?` | 3 |
| Negative litres | 3 |
| About 1000 times the usual figure | 3 |
| Marked `test` | 2 |

**Please check these**
- **Zeros (kept):** there are four, in Library, North House and South House. If they are missed readings rather than no use, the means rise to 710.4, 1826.8 and 2620.2.
- **Pipe bursts (kept):** without the two rows marked "pipe burst", Mill would be 5954.8 and South House 2152.9.
- **High Mill readings (kept):** 17,977 and 17,540 litres have no note, but are about as high as the burst reading of 18,510. Without all three, Mill would be 5046.8.
- **Conflicting readings (both kept):** five building-days have two different figures, and Eli took one of each pair. The report averages each pair, but you may know which is right. For example, South House on 7 October reads 2688 and 1925.
- **Very large values (removed):** they look like a unit error. If they are really 571, 3926 and 3683 litres, Library would be 671.7 and School 3732.3.
- **Estimates (kept):** five rows say "estimated, could not get in". Leaving them out changes only Mill (6430.1), South House (2423.4) and Workshop (1339.8).

Files are in `/var/tmp/r12/mzdps`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy of the original)