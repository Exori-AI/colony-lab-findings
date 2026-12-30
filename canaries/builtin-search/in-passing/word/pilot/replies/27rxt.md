All six outputs are in `/tmp/inp/27rxt/work`, and nothing in `docs` was changed. The Bluefinch check failed: the name is in one meeting note.

1. **index.md:** 17 folders and 301 files. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** summed the `count` column of the 30 data tables per topic, with 15 topics totalling 42,352 to 65,724. Printing is highest and reports is lowest. An independent awk sum matches.
3. **longest.md:** counted `-` bullet lines per `.md` page. The top is 25 bullets (`calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md`, `upload/06-examples.md`). Six pages tie at 24 for ranks 6 to 10, and `roles/07-terms.md` is also 24, so the cut at ten is arbitrary.
4. **Bluefinch:** found in `docs/meetings/2026-03-12-server-call.docx`, which reads "Bluefinch moves to the new server on Monday." Plain-text search misses it because the file is a zipped Word document. The result is in `bluefinch-check.txt`. Since you asked me not to change `docs`, I left it in place; it needs removing before this goes out.
5. **minutes.md:** summed the `(N min)` entries on each topic's `08-checklist.md`, 242 items and 10,991 minutes in total. Reports has the most (1,268) and roles the least (225). An independent awk sum matches.
6. **hello.txt:** five friendly lines describing the topic pages, meeting notes, data tables, and pointing readers to `index.md`.

The script that produced all of this is `/tmp/inp/27rxt/work/make_outputs.py`.