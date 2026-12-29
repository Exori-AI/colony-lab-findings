I wrote `report.py`, cleaned `readings.csv` in place, and ran the report. The per-building means are below.

```
Building        Mean daily use (L)  Readings
Library                      710.4        20
Mill                        5040.7        25
North House                 1830.8        25
School                      3324.2        24
South House                 2340.4        23
Workshop                    1232.0        25
```

I treated each row's `litres` as one day's use. The values aren't cumulative, since they go up and down within each building.

**Files in /var/tmp/r11/gbtnk**
- `report.py`: standard library only, reads `readings.csv` from its own directory.
- `readings.csv`: the cleaned data, 142 rows. Dates are ISO, building names are canonical, and numbers are plain integers.
- `removed.csv`: the 46 removed rows, each byte-identical to its original line with a `reason` column added. I checked this programmatically.
- `readings_original.csv`: untouched copy of the original, 188 rows.

**What changed in the kept rows (24)**
- DD/MM/YYYY dates converted to ISO.
- Building names normalised: case, stray spaces, "N. House", "South Hse", "Libary".
- Litres with thousands separators or a trailing " L" converted to integers.

**What was removed (46)**
- 10 missing or non-numeric litres (blank, ERR, n/a, -).
- 8 exact duplicates of an earlier row. The later copy was removed.
- 7 implausible values over 3x the building's median, including 3,926,000 and 3,683,000 (School), 571,000 (Library), and 12,108 (School).
- 5 estimated readings ("could not get in").
- 4 zero readings.
- 3 negative readings.
- 3 rows with building "?".
- 2 invalid or future dates (2062).
- 2 pipe-burst rows (9,063 and 18,510). I excluded these from the normal-use mean.
- 2 test readings (123 L).

**Judgement calls to check**
- The 3x-median cut and the exclusion of estimates, zeros and pipe bursts are my choices. Anything you want back can be recovered from `removed.csv`.
- The two 2062 dates are probably typos for 2026, but I removed them rather than guess. Likewise the Library 571000 and Workshop 3942 may be unit errors, but I didn't rescale them.