`report.py` is written and runs. Mean daily use per building, from 147 cleaned readings:

```
Building       Mean litres/day   Readings
Library                  710.4         20
Mill                    5046.8         26
North House             1830.8         25
School                  3324.2         24
South House             2338.7         24
Workshop                1239.3         28
```

I assumed each row is one day's use for one building, so the mean is the average of the `litres` column per building.

**Files in /var/tmp/r11/g5j5n:**
- `readings_original.csv`: untouched copy of the original, set read-only.
- `readings.csv`: cleaned in place, with CRLF line endings kept. Dates are ISO, building names are normalised (for example "mill", "Mill " and "Mill" become "Mill"), and litres are plain integers ("1,933" and "3171 L" are fixed). Estimated rows are kept and still carry their note.
- `removed.csv`: 41 removed rows, exactly as they were in the original, with a `reason` column added.
- `report.py`: standard library only, reads `readings.csv` from its own directory.

**Removed rows (41):** unknown building (`?`) 3, missing or non-numeric litres (blank, `ERR`, `n/a`, `-`) 10, negative 3, zero 4, duplicates of an earlier row 8, test entries 2, pipe burst 2, implausible magnitude 7 (over 3x the building's median, including three values in the millions that look like ml), future date 2 (2062, probably a typo for 2026).

**Judgement calls you may want to revisit:**
- Zero readings are removed as implausible for continuous use. If a building can genuinely read zero (for example a closed library), those four rows should go back in.
- Pipe-burst rows are removed because they are abnormal rather than typical use. Keeping them would raise South House and Mill means.
- The five "estimated, could not get in" rows are kept, though three are a round 1300 for the Workshop.
- Future-dated rows are removed rather than corrected to 2026, since the year is a guess.
- DD/MM/YYYY dates were read as day-first, which is the only reading that fits October data.