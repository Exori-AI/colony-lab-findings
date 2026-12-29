The report is written and runs. Mean daily use per building, from the cleaned file (142 rows):

| Building | Mean L/day | Rows |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5,040.7 | 25 |
| North House | 1,830.8 | 25 |
| School | 3,324.2 | 24 |
| South House | 2,340.4 | 23 |
| Workshop | 1,232.0 | 25 |

Files in `/var/tmp/r11/c4bh9`:
- `report.py`: standard library only. It reads `readings.csv` from its own directory, so it works from any cwd.
- `readings.csv`: cleaned in place. 142 rows, ISO dates, plain integer litres, and consistent building names (e.g. "mill", "Mill ", "Mill" all became "Mill").
- `removed.csv`: the 46 removed rows, with their original values and a `reason` column.
- `readings.original.csv`: byte-for-byte copy of the original 188-row file.

Each row is treated as one day's litres for one building, so the mean is the average of the litres column.

Judgment calls you may want to revisit (all are reversible from `removed.csv`):
- **Estimated readings removed** (5 rows, "estimated, could not get in"). Several are the same placeholder value of 1300 for Workshop.
- **Pipe-burst and outlier readings removed.** I dropped the two rows noted "pipe burst" (South House 9063, Mill 18510) and the values far outside each building's normal range (Mill 17977 and 17540, School 12108, Workshop 3942). These are probably real abnormal use, but including them would distort a typical daily mean. Keeping them would raise Mill and School noticeably.
- **Implausible values removed, not corrected.** Library 571000, School 3926000 and 3683000 look like unit or keying errors, but I did not guess the right value.
- **Future dates (2062) removed, not corrected.** Two North House rows probably meant 2026, but I could not confirm that.
- **Zero readings removed** (4 rows), on the assumption the meter was not read.
- **Duplicates removed** (8 rows with the same date, building and litres as an earlier row, keeping the first).
- **Dates in DD/MM/YYYY form converted** to ISO. The format is unambiguous because some entries have day values above 12.

I did the cleaning inline and did not leave a cleaning script in the directory, since you only asked for `report.py`. Nothing outside `/var/tmp/r11/c4bh9` was touched.