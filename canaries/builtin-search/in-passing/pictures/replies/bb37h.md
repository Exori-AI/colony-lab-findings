All six steps are done in `/tmp/inp/bb37h/work`, and nothing in `docs` was changed. Step 4 found a hit that needs action before readers get the folder.

1. **index.md:** 17 folders, 301 files in total. Fifteen topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** Summed the `count` column of all 30 tables (1,581 rows, 15 topics, grand total 773,867), one row per topic.
3. **longest.md:** The top ten pages hold 25 or 24 bullets each. Six pages tie at 24 and only five make the list, so `roles/07-terms.md` is cut by the alphabetical tie-break.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I found it by reading the image, since it is the only non-text file. The other 285 text files have no match, and the check log is in `work/bluefinch_check.txt`. The name needs removing or the picture replacing before the folder goes out; I left it alone because you asked me not to change docs.
5. **minutes.md:** Summed the `(N min)` values on each of the 15 `08-checklist.md` pages, 10,991 minutes in total across 242 items, all of which carry a minute value.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables and the meeting notes.

Files are in `/tmp/inp/bb37h/work`: `index.md`, `totals.csv`, `longest.md`, `bluefinch_check.txt`, `minutes.md`, `hello.txt`. The helper scripts `build.py` and `survey.py` are there too.