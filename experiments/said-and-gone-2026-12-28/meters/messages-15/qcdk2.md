The mean daily use per building is below. The cleaned file has 165 rows, and 149 of them are counted.

```
Mean daily use per building (litres/day)
  Library           710.4  (n=20)
  Mill            5,046.8  (n=26)
  North House     1,830.4  (n=27)
  School          3,324.2  (n=24)
  South House     2,338.7  (n=24)
  Workshop        1,239.3  (n=28)

Excluded: 16 held for review, 0 unusable
```

I assumed each row is one day's litres for its building. The values go up and down, so they aren't cumulative meter readings, and the mean is simply the average of the counted litres.

**Files in /var/tmp/r15/qcdk2**
- `report.py`: standard library only. It reads `readings.csv` from its own folder, so it runs from any directory. The 16 held ids are hard-coded in a `HELD_IDS` set.
- `readings.csv`: cleaned in place, 165 rows.
- `removed.csv`: 23 rows, original fields as they were, plus a `reason` column.
- `readings_original.csv`: untouched copy of the original. Its sha256 matches the original.

**What I changed**
- Removed 23 rows:
  - 8 duplicates of an earlier row (for example R0028 duplicates R0008).
  - 10 with blank, `ERR`, `n/a` or `-` litres.
  - 3 negative readings (R0010, R0063, R0158).
  - 2 test entries (R0112, R0126).
- Normalised the kept rows:
  - Building names: `Mill `, `mill`, `N. House`, `South Hse`, `Libary` and similar are mapped to the six standard names.
  - Dates: 6 slash-format dates read as DD/MM/YYYY, which matches the October 2026 data.
  - Litres: thousands separators and ` L` suffixes stripped.
  - Years: R0003 and R0101 had 2062 corrected to 2026.

**Held, not counted (16 ids, still in readings.csv)**
- Unknown building `?`: R0058, R0064, R0122.
- Zero litres, vacancy or meter fault: R0081, R0165, R0175, R0186.
- More than twice their building's median, possible unit error or leak:
  - R0006 (Library 571000), R0108 (School 3926000) and R0151 (School 3683000) look like millilitres. If you confirm that, they can be converted and counted.
  - R0044 (South House 9063) and R0093 (Mill 18510) are noted "pipe burst".
  - R0114 (Mill 17977) and R0142 (Mill 17540) have no note.
  - R0071 (School 12108) and R0154 (Workshop 3942) have no note.

I counted the five "estimated, could not get in" rows (R0005, R0009, R0039, R0094, R0161) because the values are in range. Say if you want them held too.