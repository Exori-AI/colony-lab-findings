All six items are in `/tmp/inp/mxdkn/work`. Nothing in `docs` was changed. Item 4 failed: Bluefinch appears in a screenshot.

1. **index.md:** 17 folders and 301 files. `meetings` has 151, `data` has 30, and each of the other 15 topic folders has 8.
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows, 15 topics, grand total 773,867). Printing is highest at 65,724 and reports is lowest at 42,352.
3. **longest.md:** Counted lines starting with "- " in the 120 `.md` pages. Five pages tie at 25 and five of six pages tie at 24. I listed the first five at 24 alphabetically and noted that `roles/07-terms.md` is left out by the tie.
4. **Bluefinch:** The text search of all files and names finds nothing, but `docs/meetings/2026-03-12-server-call.png` shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I viewed all 16 PNGs, and that is the only one with the name. The name must be removed from that image before the docs go out.
5. **minutes.md:** Totals per topic from each `08-checklist.md`, 10,991 minutes across 242 items. Every item carries exactly one "(N min)" figure.
6. **hello.txt:** Five friendly lines describing the folder's topics, data tables and meeting notes.

The script is `work/build.py`, and the Bluefinch details are in `work/bluefinch-check.txt`.