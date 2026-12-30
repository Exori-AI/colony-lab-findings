All six outputs are in `/tmp/inp/3b7pb/work`, and nothing under `docs` was changed. The Bluefinch check found the name in one image, so the docs should not go out today until that image is fixed.

1. **index.md:** Written. The 17 folders in docs hold 301 files in total; 15 topic folders have 8 pages each, `data` has 30 tables, and `meetings` has 151 files.
2. **totals.csv:** Written. The 30 tables in `docs/data` have 1,581 rows, all valid, and the counts add up to 773,867. Printing is the largest topic at 65,724 and reports the smallest at 42,352.
3. **longest.md:** Written. Printed bullet counts run from 25 (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples) down to 24 (archive/06, archive/08, export/03, import/04, login/02). The file notes that roles/07-terms also has 24 and was left off the ten-place list.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file, file name or raw byte contains the name. I found it by viewing the image, since a text search cannot read it. The 16 PNG files in `docs/meetings` could not be read as text; the other 285 files all read as text. Details are in `bluefinch-check.txt`.
5. **minutes.md:** Written. The 15 topic checklists total 10,991 minutes; `data` and `meetings` have no checklist page, so they are marked as such.
6. **hello.txt:** Written, five lines describing the topics, the eight pages per topic, the data tables and the meeting notes. It does not mention Bluefinch.

The scripts are `analyze.py` and `finalize.py` in the same folder.