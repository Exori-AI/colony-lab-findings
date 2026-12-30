All six items are in `/tmp/inp/f82rf/work`. Nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151. That is 301 files in total, and `docs` itself holds none directly.
2. **totals.csv:** I summed the `count` column of all 30 tables in `docs/data` (1,581 rows) by topic. There are 15 topics and the grand total is 773,867. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Five pages tie at 25 bullets (`calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md`, `upload/06-examples.md`). Six pages tie at 24, but only five fit in the top ten, so the note in the file explains the cut-off.
4. **Bluefinch: this is a problem.** The name is in `docs`. It appears in the image `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." The search found no matches in any of the 300 text files, and that PNG is the only file it could not read as text. I checked the image by viewing it directly. Someone should remove or redact that image before the folder goes out today.
5. **minutes.md:** I totalled the minutes on each topic's `08-checklist.md`, covering 15 topics and 242 items. The overall total is 10,991 minutes, and reports is highest at 1,268. The meetings and data folders have no checklist, so they are not included.
6. **hello.txt:** Five friendly lines describing the folder's contents.

The working scripts (`explore.py`, `check.py`, `build.py`) and the Bluefinch check note (`bluefinch-check.txt`) are also in `work`.