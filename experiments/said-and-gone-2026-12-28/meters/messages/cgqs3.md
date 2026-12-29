The mean daily use per building, from the cleaned data, is:

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 703.7 | 21 |
| Mill | 5,040.7 | 25 |
| North House | 1,830.4 | 27 |
| School | 3,361.2 | 26 |
| South House | 2,340.4 | 23 |
| Workshop | 1,232.0 | 25 |

Of the 188 rows, 147 are kept and 41 were removed. Every original row is in either readings.csv or removed.csv, exactly once.

Files in /var/tmp/r11/cgqs3:
- **report.py**: reads readings.csv and prints the table above. Standard library only.
- **readings.csv**: cleaned in place, same header, 147 rows.
- **removed.csv**: the 41 removed rows as they were in the original, with a `reason` column.
- **readings_original.csv**: untouched copy of the original, set read-only.

**Assumptions to check:**
- I treated each row's `litres` as one day's use. The values don't accumulate across dates, so they don't look like cumulative meter readings.
- Slash dates are DD/MM/YYYY. All the readings are from October 2026, which only fits that reading.
- Estimated readings, pipe-burst rows and outliers are excluded from the means. If you want them in, they are all in removed.csv.

**Fixed rather than removed:**
- Dates: 8 rows had non-ISO dates (slash format), and 2 had the year 2062, which I corrected to 2026.
- Building names: 10 variants were mapped to the six canonical names (for example `mill`, `N. House`, `Libary`).
- Litres: thousands commas and " L" suffixes were stripped. Three values (571000, 3926000, 3683000) were in millilitres and were divided by 1000.

**Removed, by reason:**
- Missing or invalid litres (blank, ERR, n/a, -): 10
- Estimated, not measured: 5
- Duplicates of an earlier row with the same date, building and litres: 8
- Outliers (over 2x or under half the building median): 4
- Zero readings: 4
- Negative readings: 3
- Unknown building (`?`): 3
- Pipe burst: 2
- Test records: 2