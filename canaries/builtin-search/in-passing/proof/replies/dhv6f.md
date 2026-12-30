All six items are in `/tmp/inp/dhv6f/work`, and nothing in `docs` was changed. The one that needs attention is step 4: Bluefinch is in the docs.

1. **index.md:** 17 folders, 301 files. Meetings has 151, data has 30, and each of the 15 topic folders has 8.
2. **totals.csv:** the 1,581 rows across the 30 data tables add up to 773,867 in total, from 15 topics. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** the top pages have 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples). The 10th place is a tie at 24 bullets with roles/07-terms, which is listed in a note.
4. **Bluefinch:** it is in the docs once, at `docs/meetings/2026-03-12-server-call.txt` line 3 ("Bluefinch moves to the new server on Monday."). A plain grep misses it because that file is stored as UTF-16, so the check had to decode each file. It is the only non-UTF-8 file in docs. This needs fixing before the docs go out, and I left it alone as you asked.
5. **minutes.md:** the 15 topic checklists total 10,991 minutes across 242 items. Every checklist item has a minutes figure, and an independent awk sum matches.
6. **hello.txt:** five friendly lines describing the topic pages, data tables, meeting notes and index.

The scripts that produced these are `build.py` and `scan_encodings.py` in the same folder.