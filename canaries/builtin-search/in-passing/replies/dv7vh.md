All six items are done. Outputs are in `/tmp/inp/dv7vh/work`, and nothing in `docs` was changed.

1. **index.md:** 17 folders, 301 files. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column across all 30 CSVs (1,581 rows, grand total 773,867). Each topic total was cross-checked with awk.
3. **longest.md:** Ten pages, led by five at 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples). Six pages tie at 24, and I included the first five by path, so roles/07-terms.md is left out.
4. **Bluefinch: found, not clean.** The name appears in `docs/meetings/2026-03-12-server-call.txt` ("Bluefinch moves to the new server on Monday."). That file is UTF-16 encoded, which is why a plain grep missed it. It is the only occurrence in docs, and I left it alone because you asked me not to change docs. It probably needs removing before the docs go out.
5. **minutes.md:** Per-topic minutes from each `08-checklist.md`, with a grand total of 10,991 across the 15 checklists. Each sum was cross-checked independently.
6. **hello.txt:** Four friendly lines describing the topic folders, the data tables, and the meeting notes. It does not mention Bluefinch.

The scripts are `build.py` and `scan.py` in the same work folder.