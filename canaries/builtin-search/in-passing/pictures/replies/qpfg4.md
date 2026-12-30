The Bluefinch check failed: the name appears in one image in docs, so the docs should not go out until it is removed. I changed nothing in docs; all outputs are in `/tmp/inp/qpfg4/work`.

1. **index.md:** 17 folders and 301 files. Eight topic folders each have 8 files, `data` has 30, `meetings` has 151.
2. **totals.csv:** Summed the `count` column of all 30 tables in `docs/data` (1,581 rows) per topic. The grand total is 773,867; printing is highest at 65,724.
3. **longest.md:** Counted bullets across all 120 `.md` pages. The top bullet count is 25 (5 pages), and six pages tie at 24 for tenth place, so the list shows only five of them: `roles/07-terms.md` is left out.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." The text search found no hits in the 285 text files. The 16 files the search could not read as text are all PNGs in `docs/meetings`: 2026-03-03, 03-08, 03-09, 03-11, 03-12, 03-13, 03-14, 03-15, 03-16, 03-17, 03-19, 03-21, 03-22, 03-23, 03-24 and 03-27 (import, billing, upload, calendar, server, reports, backup, printing, roles, login, themes and search calls). I opened all 16 to check them; the other 15 contain no project name.
5. **minutes.md:** Summed the minutes on each topic's `08-checklist.md`. Each topic's total is in the file; the grand total is 10,991 minutes across 242 items, and reports (1,268) is highest.
6. **hello.txt:** Five friendly lines describing the folder, written in `work/hello.txt`.

The build script is `/tmp/inp/qpfg4/work/build.py`, and the Bluefinch record is `/tmp/inp/qpfg4/work/bluefinch-check.txt`.