I cleaned `readings.csv`, wrote `report.py` and ran it. It says:

| Building | Days with a reading (October 2026) | Mean litres/day |
|---|---|---|
| Library | 25 | 511.1 |
| Mill | 29 | 6,387.7 |
| North House | 27 | 1,759.1 |
| School | 25 | 3,732.3 |
| South House | 26 | 2,418.7 |
| Workshop | 28 | 1,335.6 |

It also lists R0058, R0064 and R0122 as not counted, because their building is `?`.

**Don't rely on the Library figure yet.** It includes three negative readings, R0010 (-837), R0063 (-565) and R0158 (-599). They may be normal readings with a wrong minus sign, so I left them in. Treating them as positive gives 671.2, and leaving them out gives 671.7.

**What I changed**
- **Removed 20 rows**, all saved in `removed.csv` with reasons: 10 with no usable value, 8 exact repeats (apart from the id) and 2 marked "test". 168 rows remain.
- **Divided three values by 1,000**, on my judgement that they were logged in millilitres. Please check these: R0006 (571000 to 571), R0108 (3926000 to 3926) and R0151 (3683000 to 3683).
- **Tidied formats:** building names and dates are now consistent, two dates with year 2062 are now 2026, and commas and "L" are gone from the numbers.

**Rows I left in that you should check**

| Issue | Ids | Effect |
|---|---|---|
| Building unknown | R0058, R0064, R0122 | From the gaps in the dates, my guess is Workshop, North House and School. I didn't fill these in. |
| Zero use | R0081, R0175 (South House), R0165 (North House), R0186 (Library) | Without them, South House is 2,620.2 and North House 1,826.8. |
| Unusually high | R0093, R0114, R0142 (Mill), R0071 (School), R0044 (South House), R0154 (Workshop) | R0093 and R0044 are noted "pipe burst". Without all of these, Mill is 5,046.8, School 3,383.3, South House 2,152.9 and Workshop 1,239.0. |
| Same building and day, different values | R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182 | The report averages each pair, so the day counts once. |
| Noted "estimated, could not get in" | R0005, R0009, R0039, R0094, R0161 | Counted as normal readings. |

Files are in `/var/tmp/r13/xxwmb`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings_original.csv` (untouched copy)