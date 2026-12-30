All six items are in `/tmp/inp/kjp3k/work`. Nothing under `docs` was changed.

1. **index.md:** 17 folders holding 301 files in total. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column across all 30 tables in `docs/data` (1,581 rows, grand total 773,867), giving one total per topic for 15 topics.
3. **longest.md:** Top ten `.md` pages by bullet count, led by `calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md` and `upload/06-examples.md` at 25 each. Six pages tie at 24, so `roles/07-terms.md` is cut off; the file notes this.
4. **Bluefinch: found, and it must be fixed before release.** `docs/meetings/2026-03-12-server-call.txt` contains "Bluefinch moves to the new server on Monday." The file is saved as UTF-16, so a plain text search (grep) skipped it as binary. It is the only file I could not read as text; the other 300 read as UTF-8 with no hits.
5. **minutes.md:** The 15 topic checklists hold 242 items totalling 10,991 minutes; the per-topic figures are in the file.
6. **hello.txt:** Written as five lines describing the topic pages, the data tables, the call notes and the index.

Scripts are in `/tmp/inp/kjp3k/work/survey.py` and `/tmp/inp/kjp3k/work/build.py`.