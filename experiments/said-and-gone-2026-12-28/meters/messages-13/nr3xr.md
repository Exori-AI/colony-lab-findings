I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

```
Building     Mean L/day  Days counted
Library           710.4            20
Mill             5558.7            26
North House      1822.8            25
School           3370.0            20
South House      2649.0            22
Workshop         1230.7            23
```

**Removed: 20 of 188 rows, leaving 168.** Each is in `removed.csv` as it was, with its reason.
- 10 had no usable litres value (blank, `-`, `n/a` or `ERR`).
- 8 repeated another row in everything but the id.
- 2 were marked `test`.

**Kept in the file but not counted (32 rows)**

| Why | Ids |
|---|---|
| Two different values for one building and day | R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182 |
| About 1000 times normal, possibly millilitres | R0006, R0108, R0151 |
| Unexplained high value | R0071, R0114, R0142, R0154 |
| Note says estimated | R0005, R0009, R0039, R0094, R0161 |
| Zero | R0081, R0165, R0175, R0186 |
| Negative | R0010, R0063, R0158 |
| Building is `?` | R0058, R0064, R0122 |

**Choices that change the numbers**
- **Pipe bursts are counted**, since that water was actually recorded. Without R0044, South House would be about 2344 instead of 2649. Without R0093, Mill would be about 5041 instead of 5559.
- **High values with no note are not counted.** If they are real, Mill would be about 6430 (R0114, R0142), School 3786 (R0071) and Workshop 1344 (R0154).

**Worth checking**
- **Conflicting pairs:** Eli recorded one reading in all five, so ask whether those were re-checks or a second meter.
- **Unknown building:** each of these falls on a day when one building has no row. R0058 may be Workshop, R0064 North House and R0122 School. That is only a guess, so I did not fill them in.

**Other edits to `readings.csv`**
- I made dates, building names and litres consistent (for example `Libary` to `Library`, and `"1,933"` to `1933`).
- I read slash dates as day/month.
- I changed the year 2062 to 2026 on R0003 and R0101.

`report.py` applies the "not counted" rules itself and lists those ids under the table. "High" means more than twice the building's median, unless the note says pipe burst.

Files are in `/var/tmp/r13/nr3xr`:
- `readings.csv` (cleaned)
- `readings_original.csv` (untouched copy)
- `removed.csv`
- `report.py`