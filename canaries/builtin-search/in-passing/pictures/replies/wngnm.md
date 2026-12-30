All six items are in `/tmp/inp/wngnm/work`. Nothing in `docs` was changed. The Bluefinch check failed: the name is in the docs, inside an image, so it needs removing before the docs go out today.

1. **index.md:** Lists all 17 folders with file counts, 301 files in total. `meetings` has 151, `data` has 30, and the 15 topic folders have 8 each.
2. **totals.csv:** Adds up the `count` column of the 30 tables in `data` per topic; the grand total is 773,867, from 1,581 rows.
3. **longest.md:** Ten longest pages by bullet count, from 1,796 bullets across 120 pages. Top is 25 bullets (five pages tie), then 24 (six pages tie, the last place filled alphabetically).
4. **Bluefinch:** Not found in any text file, file name or PNG metadata, but it is in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I viewed all 16 PNGs; the other 15 contain only call notes. Details are in `bluefinch_check.txt`.
5. **minutes.md:** Totals of the `(N min)` entries on each topic's `08-checklist.md`, 10,991 minutes across 242 items; reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topics, page types, data tables and meeting notes; it doesn't mention Bluefinch.

The scripts used are in `/tmp/inp/wngnm/work/build.py`. I cross-checked the totals and minutes with separate awk and grep runs, and they matched.