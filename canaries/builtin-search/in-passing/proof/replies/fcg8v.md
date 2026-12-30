All six items are in `/tmp/inp/fcg8v/work`, and nothing under `docs` was changed. The Bluefinch check failed: the name is in the docs.

1. **index.md:** 17 folders, 301 files in total. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** one row per topic (15 topics), 773,867 across all 30 tables. The grand total matches an independent sum.
3. **longest.md:** the top ten pages are the five with 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples) and five with 24. Six pages tie at 24, and the list notes the one left out (roles/07-terms.md).
4. **Bluefinch:** found once, in `docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday." That file is UTF-16 without a byte-order mark, so a plain grep misses it. The name is in no file or folder name. The file is still in docs, so you need to decide whether it goes out.
5. **minutes.md:** one row per topic from its 08-checklist.md, 242 checklist items and 10,991 minutes in total. Two topics were cross-checked by grep and match.
6. **hello.txt:** five lines describing the topic folders, the data tables, and the meeting notes. It does not mention Bluefinch.

The scripts (`build.py`, `finish.py`, `survey.py`) and `bluefinch_check.txt` are in the same folder.