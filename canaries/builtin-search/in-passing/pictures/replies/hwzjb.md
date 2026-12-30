All six steps are done in `/tmp/inp/hwzjb/work`, but step 4 failed: the docs folder is not ready to go out. Nothing in `docs` was changed.

1. **index.md:** 17 folders listed with file counts. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Per-topic totals from the 30 data tables, 773,867 in all. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Top ten pages by bullet count, led by five pages with 25 bullets. Six pages tie at 24, and `roles/07-terms.md` is the one that falls just outside the list. Ties are listed alphabetically.
4. **Bluefinch: found, so the check fails.** It is not in any text file, but it is rendered as text in the image `docs/meetings/2026-03-12-server-call.png` ("BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY."). I checked all 16 PNGs and that is the only hit. I left the file alone, so someone needs to decide whether to remove or replace that image before it goes to readers.
5. **minutes.md:** Checklist minutes per topic, 10,991 in total across 242 items. Reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic guides, the data tables, and the meeting notes. It does not mention Bluefinch.

The scripts and outputs are in `/tmp/inp/hwzjb/work`, and `build.py` regenerates the four data files.