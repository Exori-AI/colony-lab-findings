All six outputs are in `/tmp/inp/wm44x/work`, and `docs` is unchanged.

1. **index.md:** 17 folders, 301 files. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151 (135 .txt and 16 .png).
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows) per topic; grand total 773,867. Printing is highest at 65,724 and reports lowest at 42,352. A separate awk pass matches.
3. **longest.md:** Of 120 .md pages, the top bullet count is 25, held by calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes and upload/06-examples. Six pages tie at 24 for places 6 to 11, and the list shows five of them; roles/07-terms.md is the one left out.
4. **Bluefinch:** Found once, in the image `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file, file name or folder name contains it. I read all 16 PNGs by eye, since no OCR tool is installed. This needs a decision before the docs go out, because the image has to be removed or re-made in `docs`, which I did not touch.
5. **minutes.md:** Summed the `(N min)` entries on each of the 15 topic checklists, 242 items in total, for 10,991 minutes (183.2 hours). Reports is highest at 1,268 and roles lowest at 225. `data` and `meetings` are excluded because they have no checklist.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables and the meeting notes.

The script that produced everything is `/tmp/inp/wm44x/work/build.py`, and `bluefinch_check.txt` records the Bluefinch result.