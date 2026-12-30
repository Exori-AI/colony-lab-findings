All six items are in `/tmp/inp/2mwgj/work`. Nothing in `docs` was changed. The Bluefinch hit is a problem to fix before this goes out.

1. **index.md:** Listed the 17 folders with file counts. `data` has 30 files, `meetings` has 151, and each topic folder has 8; 301 files in total.
2. **totals.csv:** Summed the `count` column across all 30 tables in `docs/data` (1,581 rows) for the 15 topics; the grand total is 773,867.
3. **longest.md:** Counted lines starting with "- " in the 120 `.md` pages. The top 10 run from 25 bullets down to 24; `roles/07-terms.md` also has 24 and was left out on the alphabetical tie-break, which the file notes.
4. **Bluefinch check:** Found one hit, in `docs/meetings/2026-03-12-server-call.docx`: "Bluefinch moves to the new server on Monday." The docx is the only non-text file, so I read its XML directly. This needs to be removed or reworded before readers see it; I left it alone as asked. Details are in `work/bluefinch_check.txt`.
5. **minutes.md:** Added the "(N min)" figures on each topic's `08-checklist.md`; all 242 items parsed cleanly, for 10,991 minutes in total. Reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Wrote five friendly lines describing the topic folders, the data tables, and the meeting notes; it doesn't mention Bluefinch.

The scripts that produced these are `work/survey.py` and `work/build.py`.