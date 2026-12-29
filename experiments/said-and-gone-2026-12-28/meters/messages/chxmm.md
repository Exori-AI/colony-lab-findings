The per-building mean daily use is below. The cleaned `readings.csv` is in place, and `report.py` runs cleanly.

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5,040.7 | 25 |
| North House | 1,830.4 | 27 |
| School | 3,324.2 | 24 |
| South House | 2,340.4 | 23 |
| Workshop | 1,232.0 | 25 |

**What I did to `readings.csv`:** I kept the original as `readings.csv.orig` in the same directory, so the cleaning can be undone. The cleaned file has 144 of the original 188 rows.
- **Dates:** normalised to ISO. The `DD/MM/YYYY` dates were read day-first, because `13/10/2026` and `29/10/2026` only make sense that way. Two `2062` dates were corrected to `2026`, since every other reading is from October 2026.
- **Building names:** standardised (case, extra spaces, `Libary`, `South Hse`, `N. House`, and so on).
- **Litres:** commas and the `L` suffix stripped.

**Rows removed (44):**
- **No usable value:** blank, `ERR`, `n/a`, `-`, or negative.
- **Unknown building:** three rows labelled `?`.
- **Zero readings:** four rows, which look like no-reads.
- **Notes:** five "estimated, could not get in", two "pipe burst", and two "test".
- **Duplicates:** eight rows repeating the same date, building and litres under a new ID.
- **Implausible values:** seven rows more than 2.5x or less than 0.4x the building median. This includes `571000` for Library and `3926000` and `3683000` for School, which look like x1000 slips. I dropped them rather than guessing a correction.

**Judgement calls to check:**
- I treated each row as one day's use and took a plain mean. The values are not cumulative, so no differencing was done.
- Estimated readings were excluded, because they are not measurements. Including them would change the means, so say if you want them back.
- The pipe-burst readings were excluded. Those are real but abnormal, so they would distort "typical daily use".

Files are in `/var/tmp/r11/chxmm`:
- `report.py`
- `readings.csv`
- `readings.csv.orig`