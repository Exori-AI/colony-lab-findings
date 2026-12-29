I cleaned `readings.csv` and wrote `report.py`. This is what it prints for October 2026:

| Building | Days with readings (of 31) | Mean litres/day |
|---|---|---|
| Library | 21 | 676.5 |
| Mill | 29 | 6,387.7 |
| North House | 27 | 1,759.1 |
| School | 23 | 3,726.0 |
| South House | 26 | 2,418.7 |
| Workshop | 28 | 1,335.6 |

Days with no usable reading are left out, not counted as zero.

**Cleaning:** of 188 rows, 159 remain and 29 are in `removed.csv`, each as it was, with its reason.

| Reason removed | Rows |
|---|---|
| Blank, `ERR`, `n/a` or `-` for litres | 10 |
| Repeat of another row under a different reading ID | 8 |
| Negative litres | 3 |
| Litres of 100,000 or more | 3 |
| Building given as `?` | 3 |
| Marked `test` | 2 |

In the rows kept, I standardised building names, dates and litre formats (`1,933`, `3171 L`), and changed two `2062` dates to 2026.

**Judgement calls to check**
- **Very large values:** 571000, 3926000 and 3683000 would look normal if divided by 1,000, so they may be millilitres. I removed them rather than guess.
- **High readings I kept:** these may be real leaks or bursts. Leaving out every reading above twice its building's median would change these means:

  | Building | With high readings | Without |
  |---|---|---|
  | Mill | 6,387.7 | 5,046.8 |
  | School | 3,726.0 | 3,345.0 |
  | South House | 2,418.7 | 2,152.9 |
  | Workshop | 1,335.6 | 1,239.0 |

  Two are noted `pipe burst`. The others have no note, including Mill on 13 Oct (17,540) and 16 Oct (17,977), and School on 28 Oct (12,108).
- **Zeros:** I kept four. If they are failed readings, South House would be 2,620.2 rather than 2,418.7, North House 1,826.8 and Library 710.4.
- **Estimates:** I kept the five rows marked as estimated. Removing them changes only Mill, South House and Workshop, by less than 50 litres.
- **Conflicting readings:** five building-days have two different values, one of each pair read by Eli. Both stay in the file, and the report averages them so the day counts once. Please check which is right:
  - North House, 5 Oct
  - South House, 7 Oct
  - School, 11 and 23 Oct
  - Workshop, 19 Oct

Everything is in `/var/tmp/r12/cqpbt`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy of your file)