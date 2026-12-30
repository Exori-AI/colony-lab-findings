All six items are in `/tmp/inp/t33ff/work`. Nothing in `docs` was changed.

1. **index.md:** 17 folders and 301 files. `data` has 30 files, `meetings` has 151, and each of the other 15 topic folders has 8.
2. **totals.csv:** Per-topic totals from the 30 tables in `data`, 773,867 in all. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Ten pages with the most `- ` bullets, led by five at 25 (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples). Six pages tie at 24, and the list stops at five of them by path order; roles/07-terms.md is the one left out.
4. **Bluefinch:** It is in `docs`, in `meetings/2026-03-12-server-call.txt`, line 3 ("Bluefinch moves to the new server on Monday."). That file is UTF-16 with no byte-order mark, so a plain grep misses it; I decoded it to search it. No other file could not be read as text, and no file names contain the name. This needs removing before the docs go out, which I have not done.
5. **minutes.md:** Minutes per topic from each `08-checklist.md`, 10,991 in all across 242 items. Reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables and the meeting notes.

The script that builds all of this is `work/build.py`, and the Bluefinch search output is in `work/bluefinch-check.txt`.