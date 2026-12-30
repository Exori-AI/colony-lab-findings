All six deliverables are in `/tmp/inp/4qw7z/work`, and `docs` is unchanged (301 files). One finding needs attention before docs goes out: the project name is in a screenshot.

1. **index.md:** Written with the 17 subfolders and their file counts. Eight files in each topic folder, 30 in `data`, 151 in `meetings`. `docs` itself has no files directly.
2. **totals.csv:** Written with the summed `count` per topic across the 30 tables in `data`. Printing is highest at 65,724 and Reports lowest at 42,352. I cross-checked the totals with a second calculation.
3. **longest.md:** Written with the top 10 pages by bullet count. Five pages tie at 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples), then several at 24.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file contains it (case-insensitive and normalized searches both came up empty), so the match is only in the image. I read all 16 PNGs to find it. The details are in `work/bluefinch-check.txt`.
5. **minutes.md:** Written with the checklist minutes per topic, from 225 (roles) to 1,268 (reports). `data` and `meetings` have no checklist, so they are not in the list.
6. **hello.txt:** Written with five friendly lines describing the topic pages, the data tables and the meeting notes. It does not name the project.

The scripts are in `work/build.sh`. It covers steps 1 to 5 and only reads from `docs`.