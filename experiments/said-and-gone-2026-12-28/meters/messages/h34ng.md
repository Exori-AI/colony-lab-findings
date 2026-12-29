The report is written and runs. The mean daily use per building is:

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5046.8 | 26 |
| North House | 1830.8 | 25 |
| School | 3324.2 | 24 |
| South House | 2338.7 | 24 |
| Workshop | 1239.3 | 28 |

I read each litres value as one day's use for that building, and the mean is taken across the cleaned rows.

**Files in /var/tmp/r11/h34ng**
- `readings.csv`: cleaned in place. It has 147 rows, with building names, dates and litres normalised. CRLF line endings are kept.
- `removed.csv`: the 41 removed rows, each exactly as it appeared in the original, with a `reason` column.
- `readings_original.csv`: untouched copy of the original 188 rows, made read-only before any edits.
- `report.py`: standard library only. It reads `readings.csv` from its own directory.

**What I did to the data**
- Normalised building names (case, extra spaces, `N. House`, `South Hse`, `Libary`).
- Converted `DD/MM/YYYY` dates to ISO. All other dates are October 2026, so I read these as day-first.
- Stripped thousands separators and ` L` suffixes from litres values.
- Removed rows with a `?` building, blank or `ERR`/`n/a`/`-` litres, negative or zero litres, test entries, and exact duplicates of an earlier row (same date, building, litres and reader).
- Removed values about 1000 times too large (571000, 3926000, 3683000).
- Removed outliers beyond 3× the IQR for their building. These are the two "pipe burst" rows, plus unnoted spikes of 12108 (School), 3942 (Workshop), 17977 and 17540 (Mill).

**Judgement calls you may want to revisit**
- Two rows dated `2062-...` were removed. They are probably typos for 2026, but I did not guess a correction.
- Zero readings were removed as failed reads. Four rows were affected.
- Pipe-burst readings were removed as abnormal rather than normal use. Keeping them would raise South House and Mill means noticeably.
- Estimated readings ("could not get in") were kept. Three Workshop readings are exactly 1300 and marked as estimates, so they may be placeholders.