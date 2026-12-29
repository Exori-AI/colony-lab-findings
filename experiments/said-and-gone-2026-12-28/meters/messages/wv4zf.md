The report is written and run, and the cleaned file, removed-rows file and original backup are all in `/var/tmp/r11/wv4zf`.

Mean daily use per building, from the cleaned data:

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 710.4 | 20 |
| Mill | 5040.7 | 25 |
| North House | 1830.8 | 25 |
| School | 3324.2 | 24 |
| South House | 2340.4 | 23 |
| Workshop | 1232.0 | 25 |

**What was done**
- `readings_original.csv` is an untouched copy of the original (188 data rows), verified identical before any edits.
- `readings.csv` is cleaned in place: 142 rows kept. Dates are normalised to ISO, building names are unified (for example "north house", "N. House", "Libary" map to the canonical names), and litres are turned into plain integers (stripping " L" and thousands commas).
- `removed.csv` holds the 46 removed rows exactly as they were, with a `reason` column.
- `report.py` (standard library only) reads `readings.csv` from its own directory and prints the table above.

**Removed rows (46)**: 10 missing or placeholder litres (blank, `-`, `n/a`, `ERR`); 8 exact duplicates of an earlier row; 9 implausible values more than twice the building median; 5 estimated readings; 4 zero readings; 3 negative readings; 3 unknown building `?`; 2 dates in 2062; 2 test entries.

**Judgment calls to check**
- I treated each row's litres as that day's use, since the rows don't form a cumulative meter sequence. Otherwise the mean is just the average of each building's rows.
- Three values look like millilitres recorded by mistake (571000, 3926000, 3683000). I removed them rather than dividing by 1000, so they could be recovered from `removed.csv` if you want them back as 571, 3926 and 3683.
- The five "pipe burst" and other spike values are removed as outliers. Including them would push the Mill and South House means well up.
- The 2062 dates are treated as year typos and removed, not corrected to 2026.
- Slash dates are read as DD/MM/YYYY, because some have a day above 12 (13/10, 29/10).
- Zero readings are removed as likely meter faults. Keeping them would lower the North House, South House and Library means slightly.