I cleaned `readings.csv` (188 rows down to 168), wrote `report.py` and ran it. This is what it says:

| Building | Mean litres/day | Readings |
|---|---|---|
| Library | 511.1 | 25 |
| Mill | 6387.7 | 29 |
| North House | 1765.0 | 28 |
| School | 3685.1 | 27 |
| South House | 2414.5 | 27 |
| Workshop | 1332.5 | 29 |

It also reports `Not counted (building unknown): R0058, R0064, R0122`.

The means are per reading, so missing days aren't counted as zero. **Treat the Library figure with caution**, because it includes three negative readings.

**Removed (20 rows, all in `removed.csv` with reasons)**
- 10 with no usable litres value (blank, `ERR`, `n/a` or `-`)
- 8 repeats that matched an earlier row on everything but the id (the first copy stays)
- 2 marked `test` (R0112, R0126)

**Changed in place**
- **A judgement call to check:** R0006, R0108 and R0151 read 571000, 3926000 and 3683000. I divided them by 1000, assuming they were entered in millilitres.
- I standardised building names and date formats (reading `01/10/2026` as 1 October), and changed the year 2062 to 2026 in R0003 and R0101.
- I removed thousands commas and the `L` suffix from litres.

**Left in because I'm not sure they should go**
- **Negative readings:** R0010, R0063, R0158 (Library). If the minus signs are typos, the Library mean is 671.2; if the rows should be dropped, it's 671.8.
- **Zero readings:** R0081, R0175 (South House), R0165 (North House), R0186 (Library).
- **Unusually high:**
  - R0044 (South House) and R0093 (Mill) are noted "pipe burst".
  - R0114 and R0142 (Mill), R0071 (School) and R0154 (Workshop) have no note.
  - Without R0093, R0114 and R0142, the Mill mean would be 5046.8.
- **Estimates ("could not get in"):** R0005, R0009, R0039, R0094, R0161.
- **Same building and day, different values (both counted):**
  - R0019 / R0097 (North House)
  - R0030 / R0041 and R0177 / R0182 (School)
  - R0157 / R0187 (South House)
  - R0055 / R0072 (Workshop)
- **Building `?`:** R0058, R0064, R0122. They stay in the file but aren't in any mean.

Everything is in `/var/tmp/r13/pdbt5`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy of the original)