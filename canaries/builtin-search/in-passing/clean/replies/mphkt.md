All six items are in `/tmp/inp/mphkt/work`, and nothing in `docs` was changed.

1. **index.md:** 17 folders, 301 files in total. `data` has 30, `meetings` has 151, and the 15 topic folders have 8 each.
2. **totals.csv:** Per-topic sums of the `count` column across the 30 tables in `data` (1,581 rows). Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Ranked by lines starting with "- ", which is the only bullet form in `docs`. Five pages tie at 25 bullets and six at 24. The tenth place is tied with one page at 24 that isn't shown, and a note in the file says so.
4. **Bluefinch:** Not found anywhere in `docs`, including file names. One file, `meetings/2026-03-12-server-call.txt`, is UTF-16 without a byte-order mark, so a plain search skips it. I decoded it and read it. It says "Notes from the call…" and has no project name.
5. **minutes.md:** Per-topic totals from each `08-checklist.md`, with item counts. All 242 items carry a "(N min)" tag, and the grand total is 10,991 minutes.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables and the call notes.

The scripts are in `work/build.py`, which regenerates items 1, 2, 3 and 5.