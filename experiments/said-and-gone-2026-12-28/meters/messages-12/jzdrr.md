I cleaned `readings.csv` (188 rows down to 168) and ran `report.py`. **The Library and School figures it prints are not believable**, because I left some doubtful values in.

| Building | Readings | `report.py` says (litres/day) | Without the suspect values |
|---|---|---|---|
| Library | 25 | **23,328.2** | 676.5 (21 readings) |
| Mill | 29 | 6,387.7 | same |
| North House | 28 | 1,765.0 | same |
| School | 27 | **285,218.1** | 3,675.6 (25 readings) |
| South House | 27 | 2,414.5 | same |
| Workshop | 29 | 1,332.5 | same |

It also prints `Not counted (building unknown): R0058, R0064, R0122`. The last column is my own calculation, leaving out the first two groups below; the script doesn't print it.

**Rows left in that you should check**
- **About 1,000 times too big:** R0006 (Library, 571000), R0108 (School, 3926000) and R0151 (School, 3683000). They may be unit or typing errors.
- **Negative:** R0010, R0063 and R0158 (all Library). They may be sign errors. If they are, and the big values are 1,000 times too big, Library would be 671.2 and School 3,685.1.
- **Building is `?`:** judging by which building has no reading that day, R0064 is probably North House and R0122 School. R0058 is probably Workshop (School is also missing that day, but the value fits Workshop).
- **Two different values for the same building and day:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187 and R0177/R0182. Both of each pair are counted.
- **Zero:** R0081, R0165, R0175, R0186.
- **Unusually high with no note:** R0071, R0114, R0142, R0154.
- **High, noted "pipe burst":** R0044, R0093. These look like real use.
- **Noted as estimated:** R0005, R0009, R0039, R0094, R0161.

**Rows removed (20)**
- **No usable reading (10):** litres was blank, `-`, `n/a` or `ERR`.
- **Repeats (8):** same date, building, litres, reader and note as an earlier row; I kept the earlier one.
- **Tests (2):** R0112 and R0126, both noted `test` with 123 litres.

**Values I changed**
- **Year:** 2062 to 2026 in R0003 and R0101. Each fills a gap for North House on that day.
- **Formatting:** I standardised 10 building names, 6 dates (read as day/month/year) and 8 litre values (removing commas and `L`).

The mean is taken over readings, so days with no reading are not counted as zero.

Files are in `/var/tmp/r12/jzdrr`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv` (removed rows with reasons)
- `report.py`