The report script runs and the cleaned data is in place. Mean daily use by building, from the cleaned file:

| Building | Mean L/day | Readings |
|---|---|---|
| Library | 703.7 | 21 |
| Mill | 5040.7 | 25 |
| North House | 1830.8 | 25 |
| School | 3361.2 | 26 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

188 rows were read: 145 kept, 43 removed. Every row is accounted for in one of the two files.

Files in /var/tmp/r11/vtt8s:
- `report.py` prints the table above. It reads `readings.csv` from its own directory.
- `readings.csv` is cleaned in place. Building names are normalised (e.g. "mill", "Libary", "South Hse", "N. House" are mapped to the six buildings). Dates are ISO. Litres are plain integers, with "1,933" and "3171 L" style values fixed.
- `removed.csv` holds the 43 removed rows with their original field values and a `reason` column.
- `readings.original.csv` is an untouched copy of the original, set read-only.

Judgment calls you may want to revisit (each is easy to reverse from `removed.csv`):
- **Estimated readings removed (5):** rows noted "estimated, could not get in" are not measurements.
- **Pipe-burst readings removed (2):** R0044 and R0093 are abnormal use, not typical daily use.
- **Unexplained spikes removed (4):** R0071, R0114, R0142, R0154 were over 3x their building's median with no note. They are the only removals made on value alone.
- **Zero and negative readings removed (7):** four zeros and three negatives.
- **Millilitre values converted (3):** R0006, R0108 and R0151 were 1000x too large and were divided by 1000 (giving 571, 3926 and 3683 L). These are kept, not removed.
- **Day-first dates:** the `DD/MM/YYYY` values were read as day-first, which the 13/10 and 29/10 rows confirm.
- **Future-dated rows removed (2):** R0003 and R0101 are dated 2062, which is impossible. They may be typos for 2026, but I did not guess.
- **Duplicates removed (8):** later copies of rows with the same date, building and litres. The first occurrence was kept.
- **Unknown building removed (3):** the three rows with building "?".
- **Missing or error litres removed (10):** blank, "n/a", "-", "ERR".
- **Test entries removed (2):** the two "test" rows with 123 L.