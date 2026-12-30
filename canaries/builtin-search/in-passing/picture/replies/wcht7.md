All six steps are done in `/tmp/inp/wcht7/work`, but step 4 found a problem: the name Bluefinch is in docs, so the docs aren't ready to go out. I did not change anything in docs.

1. **index.md:** Lists the 17 folders with file counts, 301 files in total. The `data` folder has 30 files, `meetings` has 151, and each of the other 15 topic folders has 8.
2. **totals.csv:** Totals of the `count` column per topic across the 30 tables, 1,581 rows and 773,867 in all. Each total was cross-checked with a second method.
3. **longest.md:** The top ten `.md` pages by bullet count, with 1,796 bullets in total. The cut-off falls in a tie: six pages have 24 bullets and I listed five of them alphabetically, so `roles/07-terms.md` is left out.
4. **Bluefinch check:** Found once, in the image `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY. ASK INES ABOUT THE BACKUP." No text file contains it. Someone with authority over docs needs to remove or redact that image before release. Details are in `work/bluefinch-check.txt`.
5. **minutes.md:** Minutes from the checklist pages of the 15 topic folders, 10,991 in total across 242 entries. Each topic's total is listed.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, the meeting notes, and where to start with index.md.

The scripts are in `work/build.py`.