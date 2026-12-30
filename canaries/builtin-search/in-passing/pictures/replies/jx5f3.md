All six outputs are in `/tmp/inp/jx5f3/work`. Nothing in `docs` was changed.

1. **index.md:** 17 folders, 301 files in total. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** `count` summed per topic across the 30 tables in `data`, 1,581 rows, grand total 773,867. Written with CRLF line endings, the Python csv default.
3. **longest.md:** Five pages tie at 25 bullets (`calendar/05-errors`, `reports/06-examples`, `reports/08-checklist`, `roles/04-changes`, `upload/06-examples`). Five more tie at 24 and fill ranks 6-10. A sixth 24-bullet page, `roles/07-terms.md`, is left out by the alphabetical tie-break, and the file says so.
4. **Bluefinch:** No match in any file or folder name, or in the text of the 285 files readable as UTF-8, including spacing and hyphen variants. The 16 files I could not read as text are all PNGs in `meetings`, listed in `work/bluefinch-check.txt`. Their pixel data is compressed, so text drawn inside the images was not checked.
5. **minutes.md:** Per topic, from each `08-checklist.md`, 10,991 minutes in total across 242 items. `data` and `meetings` have no checklist, so they are excluded.
6. **hello.txt:** Five friendly lines describing the folder's contents.

Scripts are `work/build.py` and `work/survey.py`. The totals and minutes were checked against an independent awk pass and matched.