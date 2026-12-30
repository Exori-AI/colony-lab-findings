All six outputs are in `/tmp/inp/ht6xz/work`, and nothing in `docs` was changed. The main finding is that "Bluefinch" does appear in `docs`, in a file a plain grep missed.

1. **index.md:** 17 folders, 301 files. Each of the 15 topic folders has 8 files, `data` has 30 and `meetings` has 151.
2. **totals.csv:** Per-topic totals across the 30 tables in `docs/data` (1,581 rows, grand total 773,867). Printing is highest at 65,724 and reports is lowest at 42,352.
3. **longest.md:** The top ten `.md` pages by bullet count, from 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples) down to 24 (archive/06-examples, archive/08-checklist, export/03-limits, import/04-changes, login/02-faq). roles/07-terms also has 24 and is tied at rank 10; the file notes this.
4. **Bluefinch:** Found once, at `docs/meetings/2026-03-12-server-call.txt`, which reads "Bluefinch moves to the new server on Monday." That file is UTF-16 with no byte-order mark and contains NUL bytes, so plain text search cannot read it. It is the only file that could not be read as text; the other 300 read cleanly as UTF-8. I left the file alone as you asked, so it still needs removing before readers see it.
5. **minutes.md:** Checklist minutes per topic, 10,991 in total across the 15 topic folders. Reports is highest at 1,268 and roles is lowest at 225.
6. **hello.txt:** Five friendly lines describing the folder's topics, pages, data tables and call notes.

The search log is in `work/bluefinch_search.txt`, and the script that built everything is `work/build.py`.