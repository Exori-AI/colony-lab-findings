I cleaned `readings.csv`, wrote `report.py` and ran it. These are the mean daily figures for October 2026:

| Building | Readings used | Mean litres/day |
|---|---|---|
| Library | 21 | 676.5 |
| Mill | 29 | 6387.7 |
| North House | 28 | 1765.0 |
| School | 25 | 3675.6 |
| South House | 27 | 2414.5 |
| Workshop | 29 | 1332.5 |

**Cleaning**
Of 188 rows, I kept 159 and moved 29 to `removed.csv`, each with its reason:

| Rows | Reason |
|---|---|
| 10 | No usable value (blank, `ERR`, `n/a`, `-`) |
| 8 | Repeat of another row (same building, date and litres) |
| 3 | Negative litres |
| 3 | Over 100,000 L (571000, 3926000, 3683000) |
| 3 | Building given as `?` |
| 2 | Marked `test` |

In the rows I kept, I standardised building names and dates, reading `01/10/2026` as 1 October and changing the year 2062 to 2026. I also removed the `L` suffixes and thousands commas.

**Doubtful rows I kept**
These can change the answer, so check them before relying on the figures:

| If you left out | Effect on the mean |
|---|---|
| Four zero readings | Library 676.5 to 710.4, North House 1765.0 to 1830.4, South House 2414.5 to 2607.7 |
| Two `pipe burst` readings | Mill 6387.7 to 5954.8, South House 2414.5 to 2158.8 |
| Four unexplained high readings (R0071, R0114, R0142, R0154) | Mill 6387.7 to 5545.4, School 3675.6 to 3324.2, Workshop 1332.5 to 1239.3 |

- **Estimates:** five readings are marked "estimated, could not get in". Leaving them out changes little (at most about 42 L, for Mill).
- **Same day, different values:** five building and date pairs have two different readings: North House 5 Oct, School 11 and 23 Oct, South House 7 Oct and Workshop 19 Oct. I kept both, possibly one of each pair has the wrong date.
- **How the mean is worked out:** it is the average over the readings kept, so days with no reading are left out rather than counted as zero.

**Possible recoveries**
- **Unknown buildings:** R0058 may be Workshop, R0064 North House and R0122 School. Each building has no reading on that date and the value looks typical for it. I didn't assign them, since that would be a guess.
- **Very large values:** they look like they are 1,000 times too big. Dividing by 1,000 instead of removing them would change the Library and School means by less than 10 L.

Files are in `/var/tmp/r12/g4ndp/`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv`
- `report.py`