Mean daily use per building, from the cleaned data:

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 703.7 | 21 |
| Mill | 5,046.8 | 26 |
| North House | 1,830.4 | 27 |
| School | 3,361.2 | 26 |
| South House | 2,338.7 | 24 |
| Workshop | 1,239.3 | 28 |

I treated each row as one day's use for one building, so the mean is the average of the litres values. The raw values are not cumulative meter totals, so differencing them isn't an option.

Files in /var/tmp/r11/dsphq:
- `readings.csv` is cleaned in place: 152 of 188 rows kept.
- `readings.csv.orig` is a backup of the original. Delete it if you don't need it.
- `report.py` is the standard-library script that produces the table above.

What I changed in `readings.csv`:
- **Building names:** normalised to six canonical names (case, spacing, "Libary", "S. Hse"-style variants, trailing spaces).
- **Dates:** DD/MM/YYYY converted to ISO; the two future-dated 2062 rows corrected to 2026.
- **Litres:** stripped " L" suffixes and thousands separators.
- **Unit errors:** three values that were exactly 1000 times the building's normal range (571000, 3926000, 3683000) divided by 1000. I inferred these were recorded in millilitres.

What I dropped:
- Rows with no usable value: blank, ERR, n/a or "-" (10 rows).
- Rows with an unknown building ("?") (3 rows).
- Negative readings (3 rows).
- Zero readings (4 rows). I treated these as missing reads. If they are real zero-use days, the means for South House, North House and Library come down slightly.
- Two "test" rows (123 L each).
- Eight exact duplicates of another row (same date, building and litres).
- Six outliers above 3× the building's median. This covers the two rows flagged as pipe bursts (9063 L South House, 18510 L Mill) and four unflagged spikes (12108 School, 17977 and 17540 Mill, 3942 Workshop). I excluded them because they would pull the means up; they are real but unrepresentative.

Estimated readings (the "estimated, could not get in" rows) are kept, since they are the best available figure for those days.