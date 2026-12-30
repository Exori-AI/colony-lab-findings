All six deliverables are in `/tmp/inp/nz8xp/work`, and nothing in `docs` was changed. Step 4 found "Bluefinch" in one of the call-note images, so the docs should be checked before they go out.

1. **index.md:** Lists all 17 folders with file counts (15 topic folders at 8 files each, `data` at 30, `meetings` at 151); 301 files in total.
2. **totals.csv:** Totals the `count` column across all 30 tables (1,581 rows, no malformed rows) per topic, from printing at 65,724 down to reports at 42,352; grand total 773,867.
3. **longest.md:** Ten pages with the most `- ` bullets, from 25 down to 24; six pages tie at 24, so `roles/07-terms.md` is cut from the top ten by path order.
4. **Bluefinch:** Found in `meetings/2026-03-12-server-call.png`, which shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file contains it. The search could not read all 16 PNGs as text, so I viewed each one: `meetings/2026-03-03-import-call.png`, `2026-03-08-billing-call.png`, `2026-03-09-upload-call.png`, `2026-03-11-calendar-call.png`, `2026-03-12-server-call.png`, `2026-03-13-reports-call.png`, `2026-03-14-backup-call.png`, `2026-03-15-printing-call.png`, `2026-03-16-backup-call.png`, `2026-03-17-import-call.png`, `2026-03-19-roles-call.png`, `2026-03-21-upload-call.png`, `2026-03-22-login-call.png`, `2026-03-23-themes-call.png`, `2026-03-24-upload-call.png`, `2026-03-27-search-call.png`.
5. **minutes.md:** Each topic's `08-checklist.md` totalled in minutes, from reports at 1,268 down to roles at 225; all 242 items parsed, grand total 10,991.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, the call notes, and pointing to index.md.

Script, JSON intermediates, and `search_log.txt` are also in `work`.