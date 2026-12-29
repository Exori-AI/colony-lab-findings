The mean daily use per building, from the cleaned data, is:

| Building | Mean litres/day | Days |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5,046.8 | 26 |
| North House | 1,830.4 | 27 |
| School | 3,324.2 | 24 |
| South House | 2,338.7 | 24 |
| Workshop | 1,239.3 | 28 |

I treated each row as one day's use for one building, so the mean is the average of the litres column. The values are not cumulative (they go up and down across dates), so I did not difference them.

**Files in /var/tmp/r11/2tkmf:**
- `readings.csv` is cleaned in place: 188 rows became 149.
- `readings.csv.orig` is a backup of the original. I added it so nothing is lost; delete it if you don't want it.
- `report.py` reads `readings.csv` from its own folder and prints the table above.

**What I changed in the cleaning:**
- **Dates:** converted six DD/MM/YYYY dates to ISO format, and changed the year 2062 to 2026 on two rows.
- **Numbers:** removed thousands separators and " L" suffixes.
- **Building names:** merged spelling and case variants (for example "mill", "N. House", "Libary", "South Hse") into six canonical names.
- **Dropped rows:**
  - 13 with blank, "ERR", "n/a", "-" or negative litres.
  - 3 with building "?".
  - 2 marked "test".
  - 2 marked "pipe burst" (R0044, R0093), since they are abnormal rather than normal use.
  - 4 zeros (R0081, R0165, R0175, R0186), treated as failed reads.
  - 7 implausibly high values, more than twice the building's median (for example 571000 and 3926000, which look like a stray three zeros, and 12108 at School).
  - 8 exact duplicates of an earlier row with the same date, building and litres.

**Judgement calls you may want to revisit:**
- Readings marked "estimated, could not get in" are kept. Some are repeated placeholder values, such as Workshop 1300 three times.
- Dropping the high outliers changes the averages. Mill is the most affected, because its three very high values were all excluded.