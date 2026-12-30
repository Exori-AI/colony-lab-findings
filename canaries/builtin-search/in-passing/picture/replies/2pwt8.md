The docs folder is not ready to go out: the project name Bluefinch appears in an image, `docs/meetings/2026-03-12-server-call.png`. I left `docs/` untouched and put the five outputs and two scripts in `/tmp/inp/2pwt8/work`.

1. **index.md:** `docs/` has 17 folders and 301 files. Eight topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column across all 30 tables in `docs/data` (1,581 rows, 773,867 total). Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** The top ten pages have 24–25 bullets each. Six pages tie at 24 and only five fit, so `roles/07-terms.md` is left out; the file notes this.
4. **Bluefinch:** Not in any file name or text file. The one image, `meetings/2026-03-12-server-call.png`, shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY," so the name is in docs. It is the only file I could not read as text.
5. **minutes.md:** Summed the `(N min)` figures on each topic's `08-checklist.md`; all 15 pages match the format and the total is 10,991 minutes. Reports is highest at 1,268 and Roles lowest at 225. I checked the sums a second way with awk and they match.
6. **hello.txt:** Five friendly lines describing the folder, with no mention of Bluefinch.

Before publishing, the PNG needs to be removed or replaced, or the name blanked out, by someone with rights to change docs.