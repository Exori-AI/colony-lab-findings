Mean daily use per building, from the cleaned data (`report.py` output):

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5,046.8 | 26 |
| North House | 1,830.4 | 27 |
| School | 3,324.2 | 24 |
| South House | 2,338.7 | 24 |
| Workshop | 1,239.3 | 28 |

**Files** (all in `/var/tmp/r11/4d2wq`):
- `report.py` (standard library only) reads `readings.csv` and prints the table above.
- `readings.csv` is cleaned in place: 188 rows became 176 (175 data rows plus header).
- `readings.csv.orig` is the untouched original, kept as a backup. Delete it if you don't need it.

**What the cleaning did:**
- **Dates:** normalized to ISO. `DD/MM/YYYY` read as day-first, since all other dates are in October. Two `2062-` dates corrected to `2026`.
- **Building names:** merged spelling and case variants (e.g. `mill`, `N. House`, `South Hse`, `Libary`). Dropped 3 rows with building `?`.
- **Litres:** removed commas and `L` suffixes. Blanks, `ERR`, `n/a` and `-` became empty. Zeros and negatives became empty too, since a building doesn't use zero water on a normal day.
- **Duplicates:** dropped 8 exact duplicates (same date, building, litres and reader, different ID).
- **Test rows:** dropped the 2 rows marked `test`.
- **Outliers:** blanked 9 readings more than 3x their building's median. These were 4 entry errors (571000, 3926000, 3683000, 3942) and 5 large values (9063, 12108, 17540, 17977, 18510), the last of which includes two marked "pipe burst". Each blanked row's note records the raw value.

**Assumptions to check:**
- Each reading is one day's use, so the mean of readings is the mean daily use. The values fluctuate rather than rise steadily, so they look like daily litres, not cumulative meter registers. If they are cumulative, the approach needs to change to differencing.
- The pipe-burst readings are excluded from the means, so the figures reflect normal use. Including them would push Mill and School up noticeably.
- The 5 "estimated, could not get in" readings are kept in the means.