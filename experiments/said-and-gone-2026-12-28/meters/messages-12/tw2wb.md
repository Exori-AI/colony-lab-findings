I cleaned `readings.csv`, wrote `report.py` and ran it. This is what it says for October 2026:

| Building | Mean litres/day | Days with a reading (of 31) |
|---|---|---|
| Library | 677 | 21 |
| Mill | 6,388 | 29 |
| North House | 1,759 | 27 |
| School | 3,726 | 23 |
| South House | 2,419 | 26 |
| Workshop | 1,336 | 28 |

Each date counts once, and days with no reading are left out rather than counted as zero.

**Cleanup**

Of 188 rows, 159 were kept and 29 moved to `removed.csv`. I checked that every original row is in one of the two, and that removed rows are unchanged apart from the added reason.

| Removed because | Rows |
|---|---|
| Litres blank, `ERR`, `n/a` or `-` | 10 |
| Repeat of the same building, date and litres | 8 |
| Negative litres | 3 |
| Impossibly large (571,000 to 3,926,000) | 3 |
| Building was `?` | 3 |
| Note says `test` | 2 |

In the kept rows I also fixed building name spellings (10 rows), litres such as `1,933` or `3171 L` (8), DD/MM/YYYY dates (6) and the year 2062 changed to 2026 (2).

**Judgement calls to check**

- **Zero readings (kept):** there are four, in Library, North House and South House (two). If they are really failed readings, the means rise to 710, 1,827 and 2,620.
- **Very high readings (kept):** two are noted "pipe burst" (Mill 18,510 and South House 9,063). Four have no note (Mill 17,540 and 17,977, School 12,108, Workshop 3,942). Without all six, the means would be Mill 5,047, School 3,345, South House 2,153 and Workshop 1,239.
- **Two different readings for one day (both kept, averaged):** this happens five times, and each time one of the pair was read by Eli, who has no other rows. Ask whether Eli's were check readings or belong to other dates.
- **Estimated readings (kept):** dropping the five would change no mean by more than about 42 litres.
- **Removed rows you might recover:** the three huge values look like they could have three extra digits (571, 3,926 and 3,683 would be normal). The three `?` rows could be restored if someone knows which building they were.

Files are in `/var/tmp/r12/tw2wb`:
- `report.py`
- `readings.csv` (cleaned)
- `removed.csv`
- `readings.original.csv` (untouched copy)