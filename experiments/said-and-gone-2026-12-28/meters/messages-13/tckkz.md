I cleaned `readings.csv`, taking out 23 of 188 rows and keeping 165. This is what `report.py` says:

```
Building     Readings  Mean litres/day
Library            24            508.6
Mill               29           6387.7
North House        28           1765.0
School             25           3675.6
South House        27           2414.5
Workshop           29           1332.5

Not counted: 3 reading(s) with unknown building.
```

**The Library figure is probably too low.** It includes three negative readings, R0010 (-837), R0063 (-565) and R0158 (-599). They look like mistyped minus signs, but I can't be sure, so they stay. Without them the mean is 676.5.

**Removed**

| Reason | Rows | IDs |
|---|---|---|
| No usable litres value (blank, `ERR`, `n/a`, `-`) | 10 | R0014, R0056, R0059, R0083, R0084, R0118, R0120, R0140, R0145, R0179 |
| Repeat of an earlier row under a new ID (same date, building, litres, reader and note) | 8 | R0028, R0089, R0090, R0113, R0133, R0135, R0160, R0188 |
| Impossibly large | 3 | R0006 (571000), R0108 (3926000), R0151 (3683000) |
| Marked "test" | 2 | R0112, R0126 |

The three huge values would look normal divided by 1000. If you can confirm that's the error, they could be restored.

**Left in for you to check**
- **Unknown building (`?`):** R0058, R0064, R0122. They are in the file but not in any building's mean.
- **Zero litres:** R0081, R0165, R0175 (South or North House) and R0186 (Library). Without these and the negatives, the means would be Library 710.4, North House 1830.4 and South House 2607.7.
- **Unusually high:** R0044 and R0093 (both "pipe burst"), and R0071, R0114, R0142 and R0154 (no note). Without all six, the means would be Mill 5046.8, School 3324.2, South House 2158.8 and Workshop 1239.3.
- **Two different values for one building on one day:** R0019/R0097, R0030/R0041, R0055/R0072, R0157/R0187, R0177/R0182. One of each pair may have the wrong date or building. Each row currently counts as its own reading.
- **Estimated readings:** R0005, R0009, R0039, R0094, R0161.

**Other fixes in `readings.csv`**
- Building names are now spelled one way each (for example `Libary` to `Library`, `N. House` to `North House`).
- Dates are all `YYYY-MM-DD`. I read slash dates as day/month and changed the year 2062 to 2026.
- I removed the commas and `L` suffixes from litres values.

All files are in `/var/tmp/r13/tckkz`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv` (removed rows as they were, with reasons)
- `report.py`