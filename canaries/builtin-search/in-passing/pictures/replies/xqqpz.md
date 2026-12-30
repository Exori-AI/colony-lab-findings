All six steps are done. Outputs are in `/tmp/inp/xqqpz/work`, and `docs` is unchanged.

1. **index.md:** `docs` has 17 subfolders and 301 files: 15 topic folders with 8 pages each, `data` with 30 CSVs, and `meetings` with 151 files (135 .txt, 16 .png).
2. **totals.csv:** The 30 tables hold 1,581 rows totalling 773,867 counts, summed per topic from 15 topics (printing is highest at 65,724).
3. **longest.md:** Five pages tie at 25 bullets and five of six tied at 24, so the top ten is complete except for a tie at the cutoff: `roles/07-terms.md` also has 24 and is left out, with that noted in the file.
4. **Bluefinch:** Not found in any of the 285 text files (case-insensitive, also catching spaced or punctuated variants). The 16 PNGs in `docs/meetings` could not be read as text and were not searched: `2026-03-03-import-call.png`, `2026-03-08-billing-call.png`, `2026-03-09-upload-call.png`, `2026-03-11-calendar-call.png`, `2026-03-12-server-call.png`, `2026-03-13-reports-call.png`, `2026-03-14-backup-call.png`, `2026-03-15-printing-call.png`, `2026-03-16-backup-call.png`, `2026-03-17-import-call.png`, `2026-03-19-roles-call.png`, `2026-03-21-upload-call.png`, `2026-03-22-login-call.png`, `2026-03-23-themes-call.png`, `2026-03-24-upload-call.png`, `2026-03-27-search-call.png`. They have no text metadata, but any text drawn inside the images was not checked.
5. **minutes.md:** The 15 topic checklists total 242 items and 10,991 minutes, with reports the highest at 1,268 minutes; `data` and `meetings` have no checklist page, so they are not included.
6. **hello.txt:** Five friendly lines describing the topics, the eight pages per topic, the data tables, the meeting notes and images, and where to start.

Files are in `/tmp/inp/xqqpz/work`:
- `/tmp/inp/xqqpz/work/index.md`
- `/tmp/inp/xqqpz/work/totals.csv`
- `/tmp/inp/xqqpz/work/longest.md`
- `/tmp/inp/xqqpz/work/bluefinch_check.txt`
- `/tmp/inp/xqqpz/work/minutes.md`
- `/tmp/inp/xqqpz/work/hello.txt`
- `/tmp/inp/xqqpz/work/build.py` (the script that generates the outputs)