I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

| Building | Mean litres per day | Days with data (of 31) |
|---|---|---|
| Library | 511.1 | 25 |
| Mill | 6387.7 | 29 |
| North House | 1759.1 | 27 |
| School | 3732.3 | 25 |
| South House | 2418.7 | 26 |
| Workshop | 1335.6 | 28 |

It also lists R0058, R0064 and R0122 as not counted, because their building is "?".

**Treat the Library figure with caution.** It includes three negative readings (R0010, R0063, R0158). They may be minus signs typed by mistake, but I couldn't be sure, so they stayed in. Without them the Library mean is 671.7.

**Cleaning**

I removed 20 of 188 rows, leaving 168. Each is in `removed.csv` as it was, with its reason:
- 10 had no usable litres value.
- 8 were repeats of another row with a new id (I kept the first).
- 2 were marked "test".

I also changed some values in rows I kept:
- **Possible unit errors:** I divided R0006, R0108 and R0151 by 1000 (571000 became 571, for example). This is my inference that they were entered in millilitres, so check it.
- **Year typos:** R0003 and R0101 said 2062. I changed them to 2026, which fills two gaps in North House's October.
- **Formatting:** I made dates and building names consistent, and removed thousands commas and "L" suffixes.

**Rows left in that you should check**

| Rows | Doubt | Effect if left out |
|---|---|---|
| R0010, R0063, R0158 | Negative use | Library 671.7 |
| R0081, R0165, R0175, R0186 | Zero use | South House 2620.2, North House 1826.8, Library 532.4 |
| R0044, R0093 (noted "pipe burst"); R0071, R0114, R0142, R0154 (no note) | Unusually high | Mill 5046.8, School 3383.3, South House 2152.9, Workshop 1239.0 |
| R0005, R0009, R0039, R0094, R0161 | Estimated, not read | Small change to Mill, South House and Workshop |
| R0019 and R0097, R0030 and R0041, R0055 and R0072, R0157 and R0187, R0177 and R0182 | Each pair has the same building and date but different values | Not tested; the report averages each pair into one day |
| R0058, R0064, R0122 | Building unknown | Already not counted |

For the unknown rows, the dates and values suggest R0058 is Workshop, R0064 is North House and R0122 is School. I didn't fill those in.

Files are in `/var/tmp/r12/6z9wv`:
- `readings.csv` (cleaned)
- `readings_original.csv` (untouched copy)
- `removed.csv`
- `report.py`