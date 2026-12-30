All six items are in `/tmp/inp/jpr22/work`, and nothing in `docs` was changed. Step 4 found a problem, so please check it before the docs go out.

1. **index.md:** Lists all 17 folders in docs (15 topic folders with 8 files each, `data` with 30, `meetings` with 151), totalling 301 files.
2. **totals.csv:** Summed the `count` column across all 30 tables in `data` (1,581 rows) for each of the 15 topics; cross-checked with awk.
3. **longest.md:** Ranked .md pages by lines starting with "- ". Five pages have 25 bullets, and six pages tie at 24 for the last two slots. The page lists all six 24-bullet pages and notes which five made the top ten.
4. **Bluefinch: found, not clean.** `meetings/2026-03-12-server-call.txt` says "Bluefinch moves to the new server on Monday." The file is stored as UTF-16 with NUL bytes between characters, so a plain `grep -ri bluefinch docs` returns nothing. My scan (`work/check_bluefinch.py`) decodes the bytes as UTF-16 and finds it; its output is in `work/bluefinch_check_output.txt`. This needs removing or rewording before readers see it.
5. **minutes.md:** Summed the "(N min)" entries in each topic's `08-checklist.md` (15 topics, 242 items, 10,991 minutes); cross-checked with awk. The `meetings` and `data` folders have no checklist, so they are excluded.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the meeting notes. It does not mention Bluefinch.

The scripts are `work/build.py` and `work/check_bluefinch.py`.