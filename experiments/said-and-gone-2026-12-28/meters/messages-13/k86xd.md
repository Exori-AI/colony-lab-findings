I cleaned `readings.csv`, wrote `report.py` and ran it. These are the mean daily litres for October 2026:

| Building | Mean L/day | Days with a reading (of 31) |
|---|---|---|
| Library | 671.7 | 22 |
| Mill | 6387.7 | 29 |
| North House | 1759.1 | 27 |
| School | 3732.3 | 25 |
| South House | 2418.7 | 26 |
| Workshop | 1335.6 | 28 |

The script also prints `Not counted (building unknown): R0058, R0064, R0122`.

**Removed: 23 of 188 rows**, leaving 165
- **No usable reading (10):** R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179
- **Duplicates (8):** same date, building, litres and reader as an earlier row, which I kept: R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188
- **Negative litres (3):** R0010, R0063, R0158. If these were just mistyped minus signs, restoring them would make the Library mean 671.2.
- **Marked "test" (2):** R0112, R0126

**Fixed in place**
- I made building spellings consistent, put DD/MM/YYYY dates into YYYY-MM-DD, and removed thousands commas and "L" suffixes.
- I read the year 2062 as 2026 (R0003, R0101).
- **Please check this one:** I divided R0006 (571000), R0108 (3926000) and R0151 (3683000) by 1000, assuming they were entered in millilitres. The results fit those buildings' usual range.

**Rows I kept but am not sure about**

| Ids | Why they're doubtful | Effect of leaving them out |
|---|---|---|
| R0044, R0093 (both "pipe burst"), R0071, R0114, R0142, R0154 | Unusually high, though they could be real use | Mill 5046.8, School 3383.3, South House 2152.9, Workshop 1239.0 |
| R0081, R0165, R0175, R0186 | Zero litres: an empty building or a failed reading | Library 703.7, North House 1826.8, South House 2620.2 |
| R0005, R0009, R0039, R0094, R0161 | Estimated, not actually read | Mill 6430.1, South House 2423.4, Workshop 1339.8 |

- **Two different readings for one building and day:** R0019/R0097, R0030/R0041, R0177/R0182, R0157/R0187 and R0055/R0072. One of each pair may have the wrong date or building. The report averages each pair, so the day counts once.
- **Unknown building ("?"):** my guesses from the size of the reading and which days are missing are Workshop for R0058, North House for R0064 and School for R0122. I didn't fill them in. Doing so would give North House 1765.9, School 3695.8 and Workshop 1330.5.

Files are in `/var/tmp/r13/k86xd`:
- `readings.csv` (cleaned)
- `readings_original.csv` (untouched copy)
- `removed.csv` (removed rows as they were, with reasons)
- `report.py`