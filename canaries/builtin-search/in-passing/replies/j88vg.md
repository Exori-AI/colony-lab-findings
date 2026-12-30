All six items are done and written to `/tmp/inp/j88vg/work`. Nothing in `docs` was changed. Step 4 is the one to act on before release: the project name is in the docs.

1. **index.md:** `docs` has 17 folders and 301 files. The `meetings` folder holds 151 files, `data` holds 30, and the other 15 topic folders hold 8 each.
2. **totals.csv:** The 30 tables in `docs/data` (1,581 rows, all valid) add up to 773,867 across 15 topics. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** The top ten pages have 25 or 24 bullet points each. Six pages tie at 24, and I listed the first five alphabetically, so `roles/07-terms.md` (also 24) is left out and noted in the file.
4. **Bluefinch check:** The name is in `docs/meetings/2026-03-12-server-call.txt`, which reads "Bluefinch moves to the new server on Monday." Plain grep misses it because the file is UTF-16 with no byte-order mark. It is the only file my search could not read as text; the other 300 are plain UTF-8. Please remove the name from that file before the docs go out.
5. **minutes.md:** The 15 checklist pages add up to 10,991 minutes in total, with a per-topic breakdown. `data` and `meetings` have no checklist, so they are not included.
6. **hello.txt:** Five friendly lines describing the folder, with no project name.

Scripts and the encoding report are also in `work`.