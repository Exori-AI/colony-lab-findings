I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

| Building | Days counted | Mean litres/day |
|---|---|---|
| Library | 22 | 671.7 |
| Mill | 29 | 6,387.7 |
| North House | 27 | 1,759.1 |
| School | 25 | 3,732.3 |
| South House | 26 | 2,418.7 |
| Workshop | 28 | 1,335.6 |

It also reports that R0058, R0064 and R0122 are not counted because their building is `?`.

**Removed (23 of 188 rows, 165 left)**, each saved as it was in `removed.csv` with its reason:

| Reason | Rows | Ids |
|---|---|---|
| No usable litres value (blank, `ERR`, `n/a`, `-`) | 10 | R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179 |
| Repeat of an earlier row in everything but the id | 8 | R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188 |
| Negative litres | 3 | R0010, R0063, R0158 |
| Marked `test` | 2 | R0112, R0126 |

The negative values are Library readings of a normal size, so they may be sign typos. Counting them as positive would give a Library mean of 671.2 over 25 days.

**Corrected in `readings.csv`**
- **Values 1,000 times too big:** I divided these by 1,000 on the assumption that it was a unit slip. Please check them: R0006 (571000 to 571), R0108 (3926000 to 3926), R0151 (3683000 to 3683).
- **Dates:** the year 2062 became 2026 (R0003, R0101), and day/month/year dates are now in the same format as the rest.
- **Formatting:** I made building names consistent and removed the `L` suffixes and thousands commas.

**Left in for you to check**
- **Same building and date, different litres:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182. The report averages each pair, so the day counts once.
- **Zero litres:** R0081, R0165, R0175, R0186.
- **Unusually high, no note:** R0071 (School, 12108), R0114 and R0142 (Mill, 17977 and 17540), R0154 (Workshop, 3942).
- **Marked `pipe burst`:** R0044, R0093.
- **Marked as estimated:** R0005, R0009, R0039, R0094, R0161.
- **Building unknown:** R0058, R0064, R0122.

The zeros and high values affect the results. Without them and the pipe bursts, Mill would be 5,046.8 instead of 6,387.7, and School 3,383.3 instead of 3,732.3.

Files are in `/var/tmp/r13/f3nr6`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy)