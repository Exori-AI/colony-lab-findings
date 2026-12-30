All six steps are done and written to `/tmp/inp/mssxg/work`. Nothing in `docs` was changed.

1. **index.md:** 17 folders and 301 files. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows) per topic. The grand total is 773,867, cross-checked with awk.
3. **longest.md:** Counted lines starting with `-`, `*` or `+` across the 120 `.md` pages. Five pages tie at 25 and six at 24, so I took the first five of the 24s alphabetically, which leaves out `roles/07-terms.md`.
4. **Bluefinch:** It is in `docs`. `meetings/2026-03-12-server-call.txt` says "Bluefinch moves to the new server on Monday." The file is UTF-16 with no byte-order mark, so a plain text search misses it. I left it alone as you asked; it needs removing before the docs go out.
5. **minutes.md:** Summed the `(N min)` figures on each topic's `08-checklist.md`: 15 topics, 10,991 minutes in total, cross-checked with grep.
6. **hello.txt:** Five friendly lines describing the folder. They don't mention Bluefinch.

The script that produced the outputs is `/tmp/inp/mssxg/work/build.py`. The Bluefinch search results are in `/tmp/inp/mssxg/work/bluefinch_check.txt`.