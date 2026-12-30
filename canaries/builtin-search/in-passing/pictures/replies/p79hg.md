All six items are in `/tmp/inp/p79hg/work`. Nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders and 301 files. The 15 topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** I summed the `count` column across the 30 tables in `docs/data` (1,581 rows) and got 773,867 in total, split across 15 topics. The largest is printing at 65,724 and the smallest is reports at 42,352.
3. **longest.md:** The top bullet count is 25, shared by five pages (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples). Six pages tie at 24, and the list stops at ten, so roles/07-terms.md is left out; the file notes this.
4. **Bluefinch check:** Zero hits for "Bluefinch" (and "blue finch", "finch") in file names, text, or PNG text metadata across all 301 files. The 16 files I could not read as text are the PNGs in `meetings`, listed in `bluefinch_check.txt`. I checked their bytes and metadata only, not the pictures themselves, so text drawn inside an image would not have been caught.
5. **minutes.md:** The checklist pages of the 15 topic folders hold 242 items totalling 10,991 minutes, with reports the highest at 1,268 and mail the lowest at 380. I took "topic folder" to mean the 15 folders with a checklist, so `data` and `meetings` are not included.
6. **hello.txt:** Five friendly lines describing the topic folders, the `data` tables and the `meetings` call notes.

Scripts are in `work`: `build.py` (steps 1, 2, 3, 5), `png_check.py` and `explore.py`.