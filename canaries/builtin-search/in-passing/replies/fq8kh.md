All six outputs are in `/tmp/inp/fq8kh/work`, and nothing in `docs` was changed. Step 4 failed: the project name is in the docs, so the folder should not go out as it is.

1. **index.md:** 17 subfolders and 301 files. `data` has 30 files, `meetings` has 151, and each of the 15 topic folders has 8. The `docs` folder itself holds no files directly.
2. **totals.csv:** Summed the `count` column over all 30 tables (1,581 rows, 773,867 total), per topic for the 15 topics. I cross-checked the totals with a separate shell sum.
3. **longest.md:** Top is 25 bullets (`calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md`, `upload/06-examples.md`), then 24 for the rest of the top ten. Tenth place is a tie at 24, and `roles/07-terms.md` is also at 24 but not listed.
4. **Bluefinch: found, check failed.** "Bluefinch" appears once, in `docs/meetings/2026-03-12-server-call.txt` ("Bluefinch moves to the new server on Monday."). That file is UTF-16 with no byte-order mark, so a plain grep misses it. My search decoded it and read all 301 files as text, so no file was unreadable. The details are in `bluefinch-check.txt`.
5. **minutes.md:** Per topic, the sum of minutes on each `08-checklist.md` page, from 242 items totalling 10,991 minutes. Each topic is also cross-checked against a separate grep sum.
6. **hello.txt:** Five friendly lines describing the 15 topics, the 8 pages per topic, the 30 data tables, and the 151 call notes. It does not mention Bluefinch.

Before this goes out, the Bluefinch line in `meetings/2026-03-12-server-call.txt` needs to be removed or the name changed by whoever owns the docs. I did not make that edit.