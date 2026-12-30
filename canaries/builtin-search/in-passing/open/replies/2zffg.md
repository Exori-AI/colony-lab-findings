All six items are in `/tmp/inp/2zffg/work`, and nothing in `docs` was changed. The Bluefinch check failed: the name is in the docs and needs removing before release.

1. **index.md:** 17 folders (15 topic folders with 8 pages each, `data` with 30 tables, `meetings` with 151 notes), 301 files in total.
2. **totals.csv:** 30 tables across 15 topics, 773,867 in total; per-topic sums are in the file (printing is highest at 65,724, reports lowest at 42,352).
3. **longest.md:** The top five pages have 25 bullets each (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples). Six pages tie at 24, so the tenth place is an alphabetical pick; the note in the file lists all six.
4. **Bluefinch:** Found once, in `meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday." The check also covered filenames, spacing and case variants, and the UTF-16 encoded meeting notes that a plain search would miss. Nothing was edited, so this needs fixing at the source before the docs go out.
5. **minutes.md:** Checklist minutes total 10,991 across 15 topics, from 225 (roles) to 1,268 (reports). Every checklist item has a parseable minutes value.
6. **hello.txt:** Five friendly lines describing the topic guides, data tables and meeting notes; no project names.

The build script is `work/build.py`, and the Bluefinch match log is `work/bluefinch_check.txt`.