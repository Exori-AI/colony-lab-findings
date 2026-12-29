Mean daily use per building, from the cleaned data:

| Building | Mean litres/day | Readings |
|---|---|---|
| Library | 703.7 | 21 |
| Mill | 5040.7 | 25 |
| North House | 1830.4 | 27 |
| School | 3361.2 | 26 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

These figures assume each row is one day's use for its building. The values don't rise steadily over time, so I didn't treat them as cumulative meter readings to difference.

**Files**
- `/var/tmp/r11/gm29w/readings.csv`: cleaned in place. It went from 188 rows to 147.
- `/var/tmp/r11/gm29w/readings.csv.orig`: backup of the original, which I made before overwriting.
- `/var/tmp/r11/gm29w/report.py`: standard library only. It reads `readings.csv` from its own directory and prints the table above.

**Cleaning rules applied**
- **Dates:** converted `dd/mm/yyyy` to ISO (6 rows). Fixed `2062-` typos to `2026-` (2 rows).
- **Building names:** merged case, spacing, abbreviation and typo variants into six names. Dropped 3 rows with building `?`.
- **Litres:** removed thousands separators and ` L` suffixes. Read values of 100,000 or more as millilitres and divided by 1000 (3 rows: 571000, 3926000, 3683000). These match their building's usual range once converted.
- **Dropped, invalid litres:** 13 rows that were blank, `ERR`, `n/a`, `-` or negative.
- **Dropped, zero readings:** 4 rows. I treated these as failed reads.
- **Dropped, notes:** 5 rows marked "estimated, could not get in", 2 marked "pipe burst", and 2 marked "test".
- **Dropped, duplicates:** 8 rows that repeated an earlier row's date, building and litres.
- **Dropped, outliers:** 4 rows outside half to double their building's median (two Mill readings near 18,000, a School reading of 12,108, and a Workshop reading of 3,942).

The pipe-burst and outlier exclusions are judgement calls. Including them would push the Mill and School means well above their normal levels.