`report.py` gives these mean daily figures for October 2026. **Don't rely on the Library figure yet**, because it includes three negative readings.

| Building | Readings | Mean litres/day |
|---|---|---|
| Library | 25 | 511.1 |
| Mill | 29 | 6387.7 |
| North House | 28 | 1765.0 |
| School | 27 | 3685.1 |
| South House | 27 | 2414.5 |
| Workshop | 29 | 1332.5 |

It also lists R0058, R0064 and R0122 as not included, because their building is "?". Each reading counts as one day, and missing days are not counted as zero.

**Cleaning**

I removed 20 of the 188 rows, leaving 168. Each removed row is in `removed.csv` as it was, with its reason:
- 10 had no reading (blank, `-`, `n/a` or `ERR`).
- 8 were repeats that differed only in reading ID. I kept the first of each.
- 2 were marked "test" (R0112, R0126).

I also fixed building spellings, day/month/year dates, the year 2062 (to 2026), and commas or "L" in the litres.

**One change to check:** R0006, R0108 and R0151 were about 1000 times too large, so I divided them by 1000 (to 571, 3926 and 3683). That is my inference, perhaps millilitres entered as litres. The old values are in the original file.

**Rows I left in that you should check**

| Rows | Concern | Effect on the mean |
|---|---|---|
| R0010, R0063, R0158 | Negative Library readings (-837, -565, -599) | 671.2 if the minus signs are typos, 671.7 without these rows |
| R0081, R0175 (South House), R0165 (North House), R0186 (Library) | Zero use: empty building or failed reading? | South House 2607.7 and North House 1830.4 without them |
| R0044 (South House), R0093 (Mill) | High, noted "pipe burst" | South House 2158.8 and Mill 5954.8 without them |
| R0114, R0142 (Mill), R0071 (School), R0154 (Workshop) | Unusually high, no note | School 3361.2 and Workshop 1239.3 without its row |
| R0005, R0009, R0039, R0095, R0162 | Noted as estimated | Not calculated |
| R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182 | Each pair has the same building and date but different readings; one may be misdated | Not calculated |
| R0058, R0064, R0122 | Building "?" | Excluded from all means |

For the "?" rows, gaps in the dates suggest R0058 is Workshop, R0064 is North House and R0122 is School. These are guesses, so I didn't fill them in.

Files are in `/var/tmp/r13/p86vn/`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy)