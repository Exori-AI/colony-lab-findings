All six items are in `/tmp/inp/gsm9b/work`, and `docs` is unchanged. One finding needs action before release: **Bluefinch is in `docs`**, in a screenshot.

1. **index.md:** 17 folders, 301 files. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** 15 topics summed over the 30 tables in `data` (1,581 rows); grand total 773,867. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Five pages tie at 25 bullets and six tie at 24. I listed the first five 24-bullet pages alphabetically, so `roles/07-terms.md` is left out of the top ten. The file notes the tie.
4. **Bluefinch:** No text file contains it. Sixteen PNG screenshots in `meetings` cannot be read as text, and I listed them in `work/bluefinch-check.txt`. I viewed all sixteen, and `meetings/2026-03-12-server-call.png` reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." Replace or remove that image before the folder goes out.
5. **minutes.md:** Totals for the 15 topic checklists, 242 tasks and 10,991 minutes in all. I counted only the 15 topic folders, since `data` and `meetings` have no checklist.
6. **hello.txt:** Five friendly lines describing the folder.

The build script and an intermediate bullet-count listing are also in `work`.