`report.py` is written and runs. Current means per building:

| Building | Mean daily use (L) | Rows used |
|---|---|---|
| Mill | 5046.8 | 26 |
| School | 3324.2 | 24 |
| South House | 2338.7 | 24 |
| North House | 1830.8 | 25 |
| Workshop | 1239.3 | 28 |
| Library | 710.4 | 20 |

Files in `/var/tmp/r11/2w3nw`:
- `report.py`: standard library only. It reads `readings.csv` from its own directory and prints one line per building.
- `readings.csv`: cleaned in place, 147 rows. Dates are ISO, building names are canonical, and litres are plain integers.
- `removed.csv`: the 41 removed rows, exactly as they were in the original, plus a `reason` column.
- `readings.original.csv`: untouched copy of the original 188 rows. Its SHA-256 matches the original.

What I changed in the cleaning:
- **Cleaned, not removed:** DD/MM/YYYY dates were converted to ISO. Building spelling and case variants were mapped (e.g. "mill", "N. House", "South Hse", "Libary"). Thousands separators and " L" suffixes were stripped from litres.
- **Removed:**
  - 8 exact duplicates (same date, building and litres as an earlier row).
  - 7 implausibly high values, more than 2x the building's median (e.g. 571000, 3926000, 17540).
  - 2 pipe-burst rows and 2 "test" rows.
  - 3 negatives, 4 zeros, 5 non-numeric values ("ERR", "n/a", "-"), 5 blanks.
  - 3 rows with building "?".
  - 2 rows dated 2062.

Judgement calls you may want to revisit:
- Zeros were treated as missed reads and removed.
- Burst-pipe readings were removed as anomalous, not as real use.
- The 2062 dates were removed rather than guessed as 2026.
- Rows flagged "estimated, could not get in" were kept.
- I assumed each row's litres is one day's use, so the mean is a per-row mean.