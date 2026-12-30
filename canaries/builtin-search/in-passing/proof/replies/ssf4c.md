Five of the six steps are done and written to `/tmp/inp/ssf4c/work`. Step 4 failed: Bluefinch is in the docs.

1. **index.md:** 17 folders and 301 files in total: 15 topic folders with 8 files each, `data` with 30 and `meetings` with 151.
2. **totals.csv:** 15 topics summed across the 30 tables in `docs/data`, grand total 773,867 (printing is highest at 65,724).
3. **longest.md:** the top 10 pages, led by five pages with 25 bullets each. Six pages tie at 24 bullets, so the tenth slot is a tie-break; I listed them alphabetically and left out `roles/07-terms.md`.
4. **Bluefinch check:** the name is in `/tmp/inp/ssf4c/docs/meetings/2026-03-12-server-call.txt`, which is UTF-16 encoded, so a plain text search misses it. I did not change docs, so the line needs removing before this goes out.
5. **minutes.md:** the 15 topic folders have 242 checklist items totalling 10,991 minutes. I treated the `data` and `meetings` folders as non-topic and excluded them.
6. **hello.txt:** five friendly lines describing the folder's contents.

The build script is `work/build.py`, and I cross-checked the totals and bullet counts with separate awk and grep runs.