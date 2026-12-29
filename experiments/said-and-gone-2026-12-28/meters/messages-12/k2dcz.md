I cleaned `readings.csv`, wrote `report.py` and ran it. It kept 168 of 188 rows and removed 20. This is what it says:

| Building | Mean litres per day | Days with data (of 31) |
|---|---|---|
| Library | 671.7 | 22 |
| Mill | 6387.7 | 29 |
| North House | 1759.1 | 27 |
| School | 3732.3 | 25 |
| South House | 2418.7 | 26 |
| Workshop | 1335.6 | 28 |

It also lists six rows left out of the means: R0010, R0063 and R0158 (negative), and R0058, R0064 and R0122 (unknown building).

**Removed (saved in `removed.csv` as they were, with reasons)**
- **No reading (10):** litres was blank, `ERR`, `n/a` or `-`.
- **Repeats (8):** same building, date, litres and reader as an earlier row, under a new id. I kept the first.
- **Test entries (2):** R0112 and R0126.

**Values I changed (please check the first)**
- **Divided by 1000, assuming they were entered in millilitres:** R0006 (571000 to 571), R0108 (3926000 to 3926) and R0151 (3683000 to 3683).
- **Year 2062 changed to 2026:** R0003 and R0101.
- **Formatting:** I made dates, building names and numbers consistent (reading `01/10/2026` as 1 October, and dropping `L` and thousands commas).

**Rows I left in for you to check**
- **Negative:** R0010, R0063, R0158. They may be real readings with a stray minus sign. Counting them as positive would make the Library mean 671.2.
- **Unknown building:** R0058, R0064, R0122. From the missing dates and usual levels, my guess is Workshop, North House and School respectively.
- **Two different readings for one building and day:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182. The report averages each pair into one day.
- **Zero:** R0081, R0165, R0175, R0186. These could be real or failed readings. Without them the means would be North House 1826.8, South House 2620.2 and Library 703.7.
- **Unusually high, no explanation:** R0114 and R0142 (Mill), R0071 (School), R0154 (Workshop).
- **High, noted "pipe burst":** R0044 (South House) and R0093 (Mill). They are included; leave them out if you want normal use.
- **Marked as estimated:** R0005, R0009, R0039, R0094, R0161. They are included.

The Mill figure depends most on these choices: without R0093, R0114 and R0142 it drops from 6387.7 to 5046.8.

Files are in `/var/tmp/r12/k2dcz`:
- `readings.csv` (cleaned)
- `readings_original.csv` (untouched copy)
- `removed.csv`
- `report.py`