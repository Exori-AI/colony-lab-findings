I cleaned `readings.csv` and wrote `report.py`. It kept 159 of the 188 rows and removed 29. This is what the report prints:

```
Building     Days  Mean litres/day
Library        21              677
Mill           29            6,388
North House    27            1,759
School         23            3,726
South House    26            2,419
Workshop       28            1,336
```

"Days" is the number of days in October 2026 with a usable reading, out of 31. Missing days are left out of the mean, not counted as zero.

**Removed rows**

| Reason | Rows |
|---|---|
| No usable litres value (blank, `ERR`, `n/a`, `-`) | 10 |
| Repeat of an earlier row (same date, building, litres and reader) | 8 |
| Negative litres | 3 |
| About 1,000 times usual (571000, 3926000, 3683000) | 3 |
| Building given as `?` | 3 |
| Marked `test` | 2 |

**Fixed rather than removed**
- Building names with different case, spacing or spelling were merged into the six names above.
- Day-first dates such as `13/10/2026` were converted, and the year `2062` was read as 2026.
- Commas and the `L` suffix were stripped from litres values.

**Judgement calls to check**

These rows are still in the data because they could be real:

| Kept | Effect if you exclude them |
|---|---|
| Six spikes (two marked "pipe burst", four unexplained: two Mill, one School, one Workshop) | Mill 6,388 to 5,047; School 3,726 to 3,345; South House 2,419 to 2,153; Workshop 1,336 to 1,239 |
| Four zero readings | South House 2,419 to 2,620; North House 1,759 to 1,827; Library 677 to 710 |
| Five readings marked "estimated" | Small: Mill becomes 6,430, South House 2,423, Workshop 1,340 |

- **Conflicting readings:** five building-days have two different values: North House 5 Oct, School 11 and 23 Oct, South House 7 Oct and Workshop 19 Oct. I kept both, and the report averages them so the day counts once.
- **Possible recoveries:** the three very large values may be millilitres, and the three negatives may be sign errors. I didn't convert them because nothing in the file confirms either explanation.

Files are in `/var/tmp/r12/xfc3g/`:
- `readings.csv` (cleaned)
- `readings.original.csv` (untouched copy)
- `removed.csv` (removed rows as they were, with a reason column)
- `report.py`