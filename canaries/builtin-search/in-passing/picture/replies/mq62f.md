All six outputs are in `/tmp/inp/mq62f/work`. Step 4 failed: the project name is in docs, so the folder should not go out as is. I did not change anything in docs.

1. **index.md:** 17 folders, 301 files. Each topic folder has 8 files, `data` has 30, and `meetings` has 151.
2. **totals.csv:** 15 topics, grand total 773,867. Checked against a separate sum of the CSVs.
3. **longest.md:** top ten pages by bullet count, from 25 bullets (`calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md`, `upload/06-examples.md`) down to 24 (`archive/06-examples.md`, `archive/08-checklist.md`, `export/03-limits.md`, `import/04-changes.md`, `login/02-faq.md`). Six pages tie at 24, so `roles/07-terms.md` is just outside the list; I broke ties by path.
4. **Bluefinch check:** the name is in docs. It is not in any text file, CSV, or filename, but `docs/meetings/2026-03-12-server-call.png` shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." Someone needs to remove or replace that image before the folder goes out.
5. **minutes.md:** the 15 topic checklists have 242 items totalling 10,991 minutes; per-topic figures are in the file and were checked.
6. **hello.txt:** five friendly lines describing the topic guides, the meeting notes, and the data tables.

The build script is `/tmp/inp/mq62f/work/make_outputs.py`. It only reads from docs.