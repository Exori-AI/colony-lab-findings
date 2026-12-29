The report runs and the cleaned data is in place. Mean daily use by building (all 159 kept rows):

| Building | Mean daily use (L) | Readings |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 6387.7 | 29 |
| North House | 1765.0 | 28 |
| School | 3675.6 | 25 |
| South House | 2414.5 | 27 |
| Workshop | 1332.5 | 29 |

The Mill, School, South House and Workshop means are pulled up by a few large readings I kept (see below). Without the flagged high values, Mill is 5046.8, School 3324.2, South House 2158.8 and Workshop 1239.3.

**What I did** (all in `/var/tmp/r11/k7hg3`)
- `readings_original.csv` is a byte-identical copy of the original taken before any edits.
- `readings.csv` is cleaned in place: 188 rows down to 159. Building names are normalised (e.g. "mill", "Mill ", "SOUTH HOUSE", "South Hse", "N. House" and "Libary" all mapped to the six real buildings). Dates in DD/MM/YYYY are converted to ISO; I read them as day-first because every other date is in October 2026. Litres with commas or a " L" suffix are converted to plain integers. CRLF line endings are kept.
- `removed.csv` holds the 29 removed rows as they were, with a `reason` column. Removals were: blank, "ERR", "n/a" or "-" litres (7); negative litres (3); unknown building "?" (3); "test" entries (2); exact duplicates of an earlier row (8); and three values about 1000x normal (R0006, R0108, R0151).
- `report.py` reads `readings.csv` from its own folder and prints the table above. It uses only the standard library.

**Assumption:** each row is one day's use, so the mean is the mean of the litres column. The readings are not cumulative totals.

**Rows I left in but you should look at** (not removed, because I wasn't sure):
- Possibly mL rather than L: R0006, R0108 and R0151 were removed as ~1000x. If they were mL they would be 571 L, 3926 L and 3683 L, which are plausible. Say if you want them restored that way.
- Future dates (2062): R0003 and R0101. The litres look fine, so I kept them.
- Zero litres: R0081, R0165, R0175, R0186.
- Pipe burst notes: R0044 (South House, 9063) and R0093 (Mill, 18510). These are real but not typical use.
- High readings with no note: R0071 (School, 12108), R0114 and R0142 (Mill, about 17,800), R0154 (Workshop, 3942).
- Estimated readings: R0005, R0009, R0039, R0094, R0161.
- Building "?" rows removed: R0058, R0064, R0122. They are in `removed.csv` if you can tell which building they belong to.