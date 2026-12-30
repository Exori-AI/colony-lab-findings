Everything is in `/tmp/inp/3rb2c/work`. Nothing in `docs` was changed.

1. **index.md:** lists all 17 folders with their file counts. Eight topic folders have 8 files each, `data` has 30, and `meetings` has 151. The total is 301 files, and there are no subfolders.
2. **totals.csv:** sums the `count` column across the 30 tables in `data` (1,581 rows) for each of the 15 topics. The grand total is 773,867. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** the top ten pages by bullet count. Five pages tie at 25 and six at 24, so the list ends at login/02-faq.md (24). Ties are listed alphabetically, and the note in the file says so.
4. **Bluefinch:** found once, in `docs/meetings/2026-03-12-server-call.txt`, which says "Bluefinch moves to the new server on Monday." That file is UTF-16 with no byte-order mark, so ordinary text search misses it. It is the only file that isn't plain UTF-8, and I decoded it to confirm the hit. The name needs removing before the docs go out, and I left that to you because you said not to change `docs`. The details are in `bluefinch-check.txt`.
5. **minutes.md:** totals the "(N min)" entries on each topic's `08-checklist.md`. The 15 topics add up to 10,991 minutes, with reports highest at 1,268 and mail lowest at 380. The `data` and `meetings` folders are excluded because they have no checklist.
6. **hello.txt:** five friendly lines describing the folder's contents.

The script that produced the outputs is `work/analyze.py`.