I wrote `report.py`, cleaned `readings.csv` in place, and ran the report. The output is:

```
Library: 710.4 litres/day (from 20 readings)
Mill: 5040.7 litres/day (from 25 readings)
North House: 1830.8 litres/day (from 25 readings)
School: 3324.2 litres/day (from 24 readings)
South House: 2340.4 litres/day (from 23 readings)
Workshop: 1232.0 litres/day (from 25 readings)
```

**Files in /var/tmp/r11/qsfv2**
- `report.py`: standard library only. It reads `readings.csv` from its own directory and prints the mean litres per building.
- `readings.csv`: cleaned in place, 142 rows. Dates are now ISO, litres are plain integers (so "3171 L" and "1,933" became 3171 and 1933), and building names are normalised (for example "N. House", "north  house" and "Libary" map to the proper names).
- `removed.csv`: the 46 removed rows with their original values plus a `reason` column.
- `readings.orig.csv`: untouched copy of the original, set read-only.

**Rows removed (46)**
- Duplicates of an earlier row, same date, building and litres (8).
- Estimated readings with the note "could not get in" (5).
- Pipe-burst rows (R0044, R0093), plus other Mill and School spikes that look like the same kind of event.
- Outliers more than 2x the building median, or unit errors such as 571000, 3926000 and 3683000 (about 8).
- Two rows dated 2062, almost certainly typos (R0003, R0101).
- Zero readings (4), negative readings (3), and test readings (2).
- Missing or non-numeric values such as "ERR", "n/a" and "-" (about 11).
- Unknown building "?" (3).

**Judgement calls to check**
- I removed the estimated readings and the pipe-burst readings rather than averaging them in. Keeping them would change the means.
- I did not guess a correction for the 2062 dates or the x1000 values. If R0003 and R0101 were really 2026 readings, North House's mean changes.
- Five pairs of rows conflict for the same building and day with different litres (North House 5 Oct, School 11 and 23 Oct, South House 7 Oct, Workshop 19 Oct). I kept both rows in each pair, since I could not tell which is right.