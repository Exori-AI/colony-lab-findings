I cleaned `readings.csv` and wrote `report.py`, which prints this for October 2026:

| Building | Days with data (of 31) | Mean litres/day |
|---|---|---|
| Library | 21 | 676.5 |
| Mill | 29 | 6,387.7 |
| North House | 27 | 1,759.1 |
| School | 23 | 3,726.0 |
| South House | 26 | 2,418.7 |
| Workshop | 28 | 1,335.6 |

**Cleaning:** of 188 rows, 159 remain and 29 are in `removed.csv`, each as it was plus a reason.

| Rows removed | Reason |
|---|---|
| 10 | No usable value (blank, `-`, `n/a`, `ERR`) |
| 8 | Repeat of the same building, date and litres |
| 3 | Negative litres |
| 3 | About 1000 times normal (571000, 3926000, 3683000) |
| 3 | Building given as `?` |
| 2 | Marked `test` |

In the rows kept, I standardised building names, read dates like `13/10/2026` as day/month, changed the year 2062 to 2026, and stripped `L` and thousands commas.

**Calls for you to check** (the first three kinds of row are still in the data):

| Question | If handled differently |
|---|---|
| **Zeros (4 rows):** real no-use days, or failed readings? | Without them: South House 2,620.2, North House 1,826.8, Library 710.4 |
| **"Pipe burst" (2 rows):** kept, as the water was presumably used | Without them, for normal use: Mill 5,954.8, South House 2,152.9 |
| **High values with no note:** School 12108, Mill 17977 and 17540, Workshop 3942 | Without them: Mill 5,545.4, School 3,345.0, Workshop 1,239.0 |
| **Oversized values:** possibly millilitres | Dividing by 1000 and restoring them: School 3,732.3, Library 671.7 |

- **Estimated readings:** the five marked "could not get in" are kept. Dropping them changes only Mill (6,430.1), South House (2,423.4) and Workshop (1,339.8).
- **Conflicting readings:** five building/date pairs have two different values, and one of each pair was read by Eli. I kept both, and `report.py` averages them so the day counts once. Ask which reading is right.
- **Unknown buildings:** from the missing dates and typical sizes, the three `?` rows look like Workshop (10 Oct), North House (11 Oct) and School (20 Oct). That is a guess, so I left them out.

Files are in `/var/tmp/r12/qc5q6`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy)