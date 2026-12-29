`report.py` is written and runs. Mean daily use per building, in litres:

| Building | Mean L/day | Readings used | Excluded |
|---|---|---|---|
| Library | 703.7 | 21 | 0 |
| Mill | 5040.7 | 25 | 2 |
| North House | 1830.4 | 27 | 0 |
| School | 3361.2 | 26 | 1 |
| South House | 2340.4 | 23 | 0 |
| Workshop | 1232.0 | 25 | 1 |

**Assumptions to check:**
- I treated each reading's litres value as one day's use. The values don't rise steadily, so they don't look like cumulative meter totals. If they are cumulative, the report needs to difference them instead.
- Unflagged spikes above twice the building median were excluded: Mill 17540 and 17977, School 12108, and Workshop 3942. Nothing in the notes explains them, so they may be real leaks. Including them would raise Mill and School substantially.

**What the cleaning did to `/var/tmp/r11/jpzrp/readings.csv`:**
- Converted CRLF line endings to LF.
- Normalised dates: six `DD/MM/YYYY` dates became ISO, and two `2062-` dates were corrected to `2026-`.
- Normalised building names, such as `mill`, `Mill `, `Libary`, `N. House` and `SOUTH HOUSE`.
- Stripped the `L` suffix and thousands separators from litres.
- Corrected three values that were exactly 1000 times too large (571000, 3926000, 3683000) by dividing by 1000. This is an inference from magnitude, so please confirm.
- Dropped 28 rows: 10 with blank or unparseable litres (`ERR`, `n/a`, `-`, blank), 7 with zero or negative litres, 8 exact duplicates, 3 with no building (`?`), and 2 marked `test`.
- Kept the 158 remaining rows, including the 5 estimated and 2 pipe-burst rows, with their notes intact. `report.py` excludes those.

The original file is still in the same directory as `readings.csv.orig`. Delete it if you don't need it.