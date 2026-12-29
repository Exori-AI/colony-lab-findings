Mean daily use per building, from the cleaned data:

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5,040.7 | 25 |
| North House | 1,830.4 | 27 |
| School | 3,324.2 | 24 |
| South House | 2,340.4 | 23 |
| Workshop | 1,232.0 | 25 |

**Cleaning (done in place on `/var/tmp/r11/rn29g/readings.csv`)**: 188 rows became 144. I kept a copy of the original as `readings.csv.orig` in the same folder, which I created, so delete it if you don't want it.
- Building names were normalised (case, stray spaces, "N. House", "South Hse", "Libary"). Rows with building `?` were dropped (3).
- Dates were converted to ISO. Slash dates were read as DD/MM/YYYY, which the 13/10 and 29/10 values confirm. Two `2062-` dates were changed to 2026.
- Litres had commas, " L" suffixes and blanks cleaned up. Dropped: missing or unparseable values (13), negatives (3), zeros (4), and values that were exactly 1000× a plausible figure (3: 571000, 3926000, 3683000). I dropped these rather than guessing the correction.
- Dropped as not representative: `test` rows (2), `estimated` reads (5), `pipe burst` rows (2), and 8 exact duplicates (same date, building, litres and reader under a different ID).
- Dropped as outliers: any value over twice its building's median (4). These were 12108 (School), 17977 and 17540 (Mill), and 3942 (Workshop). The two Mill values have no note, so this is a judgement call.

**Assumptions**: each row's `litres` is that day's use, so the mean of litres is the mean daily use. Excluding pipe-burst and estimated reads is my call; say if you want them included.

**Files**: `/var/tmp/r11/rn29g/report.py` (standard library only; reads `readings.csv` from its own folder) and the cleaned `/var/tmp/r11/rn29g/readings.csv`.