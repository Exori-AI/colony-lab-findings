I cleaned `readings.csv` and wrote `report.py`. This is what it prints:

| Building | Mean litres/day | Days with data (of 31) |
|---|---|---|
| Library | 676.5 | 21 |
| Mill | 6387.7 | 29 |
| North House | 1759.1 | 27 |
| School | 3726.0 | 23 |
| South House | 2418.7 | 26 |
| Workshop | 1335.6 | 28 |

Days with no usable reading are left out of the mean, not counted as zero.

**Cleanup**
Of 188 rows, 159 remain and 29 are in `removed.csv`:

| Reason removed | Rows |
|---|---|
| No usable value (blank, `-`, `n/a`, `ERR`) | 10 |
| Duplicate of another row (same date, building, litres and reader) | 8 |
| Negative litres | 3 |
| Building recorded as `?` | 3 |
| About 1000 times the usual figure (571000, 3926000, 3683000) | 3 |
| Marked "test" | 2 |

In the rows I kept, I standardised building names and dates (reading `01/10/2026` as 1 October), changed the year 2062 to 2026, and removed `L` and thousands commas from the numbers.

**Judgement calls to check**
- **High readings (kept):** this matters most. Six readings are more than twice their building's median. Without them, Mill drops from 6387.7 to 5046.8, South House to 2152.9, School to 3345.0 and Workshop to 1239.0.
  - Two are noted "pipe burst": South House on 3 October and Mill on 2 October.
  - Four have no note: Mill on 13 and 16 October (about 17,500–18,000), School on 28 October (12,108) and Workshop on 6 October (3,942). Check these.
- **Zeros (four, kept):** if they are failed readings rather than no use, South House would be 2620.2, North House 1826.8 and Library 710.4.
- **Two different figures for one day (five cases):** the second is always by Eli. I kept both in the file, and `report.py` averages them into one day. If Eli's should be dropped, or should replace the other figure, tell me.
- **Estimates (five, kept):** those noted "could not get in" change the means only slightly if excluded (Mill moves most, to 6430.1).
- **The 1000-times values:** they may have been entered in millilitres. Converting them instead of removing them would give Library 671.7 and School 3732.3.

All files are in `/var/tmp/r12/z6nqr/`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv` (the removed rows as they were, plus a reason column)
- `readings.original.csv` (untouched copy)