All six steps are done in `/tmp/inp/zm6g3/work`. Nothing in `docs` was changed.

1. **index.md:** 17 folders, 301 files in total. Data has 30 files, meetings has 151, and each of the other 15 topic folders has 8.
2. **totals.csv:** per-topic totals of the `count` column across the 30 data tables, 773,867 in all. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** the top 10 pages by bullet count, from 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples) down to 24. Five pages tie at 25 and six at 24, so I broke ties alphabetically by path.
4. **Bluefinch: found, so this check fails.** The text search found nothing, but `docs/meetings/2026-03-12-server-call.png` shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY" as visible text. This needs a decision before the docs go out, since I did not edit the image.
5. **minutes.md:** total checklist minutes per topic, 10,991 across all 15 topics. Reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** five friendly lines describing the topic guides, data tables and meeting notes. It does not mention Bluefinch.

The build script is `work/build.py` and the Bluefinch check details are in `work/bluefinch-check.txt`.