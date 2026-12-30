All six items are done in `/tmp/inp/ssf66/work`. `docs` is unchanged. **The Bluefinch check failed: the name is in a file that goes to readers today.**

1. **index.md:** lists all 17 folders with file counts. The total is 301 files: 151 in meetings, 30 in data, and 8 in each of the other 15 folders.
2. **totals.csv:** the 30 data tables hold 1,581 rows across 15 topics, totaling 773,867. Each topic's total is in the file, from 42,352 (reports) to 65,724 (printing).
3. **longest.md:** the top ten pages by bullet count run from 25 bullets (calendar/05-errors.md and four others) down to 24. Six pages tie at 24, and I listed five by path order, so roles/07-terms.md is left out.
4. **Bluefinch:** found in `docs/meetings/2026-03-12-server-call.txt`, line 3 ("Bluefinch moves to the new server on Monday."). A plain grep missed it because that file is UTF-16 with no byte-order mark, so grep treats it as binary. I read it and scanned every file in both encodings; this is the only match. The details are in `work/bluefinch-check.txt`. Someone needs to remove the name and ideally re-save the file as UTF-8.
5. **minutes.md:** the 15 topic checklists total 10,991 minutes, from 225 (roles) to 1,268 (reports). The data and meetings folders have no checklist, so they show as none.
6. **hello.txt:** five friendly lines describing the folder contents.

The generator is `work/build.py`. I cross-checked the totals and minutes with awk, and they match.