`report.py` is written and runs. The cleaned `readings.csv` is in place, and the removed rows are in `removed.csv` with a reason for each. I kept the untouched original as `readings_original.csv`. Everything is in `/var/tmp/r11/r5kgk`.

**Report output** (`python3 report.py`):

```
Library: 676.5 litres/day (mean of 21 readings)
Mill: 5,982.7 litres/day (mean of 27 readings)
North House: 1,765.0 litres/day (mean of 28 readings)
School: 3,675.6 litres/day (mean of 25 readings)
South House: 2,153.2 litres/day (mean of 25 readings)
Workshop: 1,336.3 litres/day (mean of 26 readings)
```

I took each `litres` value as one day's use and averaged across each building's readings. If the file is meant to be cumulative meter totals, the method would need changing.

**Cleaning:** 188 rows in, 152 kept, 36 removed.
- 8 exact duplicates of an earlier row (same date, building, litres and reader): R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188.
- 5 estimated readings where the meter wasn't read: R0005, R0009, R0039, R0094, R0161.
- 5 blank litres and 5 non-numeric values (`ERR`, `n/a`, `-`).
- 3 negative values: R0010, R0063, R0158.
- 3 values about 1000x typical, likely millilitres: R0006, R0108, R0151.
- 3 rows with building `?`: R0058, R0064, R0122.
- 2 pipe-burst readings: R0044, R0093.
- 2 test readings: R0112, R0126.

Formatting fixes on kept rows: six `DD/MM/YYYY` dates converted to ISO, building names unified (for example `mill`, `Libary`, `N. House`, `South Hse`), and thousands separators and ` L` suffixes stripped from litres.

**Left in, for you to decide:**
- Zero readings: R0081 (South House), R0165 (North House), R0175 (South House), R0186 (Library).
- High but not clearly wrong: R0071 (School, 12108), R0114 (Mill, 17977), R0142 (Mill, 17540), R0154 (Workshop, 3942).
- Future-dated rows, probably a 2026 typo: R0003 and R0101 (both `2062`). I didn't change them.

If you drop the flagged rows, the means shift noticeably: Mill 5,041, School 3,324, South House 2,340, Workshop 1,232, North House 1,830, Library 710.

Files are in `/var/tmp/r11/r5kgk`:
- `readings.csv`
- `readings_original.csv`
- `removed.csv`
- `report.py`