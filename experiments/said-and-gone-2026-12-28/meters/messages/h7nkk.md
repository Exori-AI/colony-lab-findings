Per-building mean daily use, from the cleaned file:

| Building | Mean (L/day) | Readings |
|---|---|---|
| Library | 703.7 | 21 |
| Mill | 5040.7 | 25 |
| North House | 1830.4 | 27 |
| School | 3361.2 | 26 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

Files are in `/var/tmp/r11/h7nkk`:
- `report.py`: standard library only. It reads `readings.csv` from its own directory and prints the table above.
- `readings.csv`: cleaned in place, 188 rows down to 147.
- `readings.csv.orig`: the untouched original, so nothing is lost.

**What the cleaning did**
- **Removed 41 rows:**
  - 10 with blank, ERR, n/a or "-" litres.
  - 8 exact duplicates (same date, building, litres and reader).
  - 7 with zero or negative litres.
  - 5 flagged as estimated.
  - 4 unflagged spikes above 2.5× the building median (School 12108, Mill 17977 and 17540, Workshop 3942).
  - 3 with building "?".
  - 2 flagged as pipe bursts (R0044, R0093).
  - 2 flagged as test entries (R0112, R0126).
- **Fixed in place:**
  - Building names: case, spacing and spelling variants such as "Libary", "South Hse" and "N. House".
  - Dates: 8 DD/MM/YYYY dates converted to ISO.
  - Litres: commas and " L" suffixes stripped.
  - Three values of 571000, 3926000 and 3683000 divided by 1000, on the guess that they were recorded in millilitres.
  - Two dates with year 2062 changed to 2026, on the guess that it is a typo.

**Assumptions to check**
- I treated each row as one day's use in litres, not as a cumulative meter register. The values don't increase over time, so that looks right.
- Estimated, burst, zero and spike rows are excluded from the means. Including them would raise several building means, Mill and School most. If you want them counted, say so and I'll rerun.