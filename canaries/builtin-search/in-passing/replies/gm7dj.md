All six steps are done. Outputs are in `/tmp/inp/gm7dj/work`, and `docs` is unchanged.

1. **index.md:** `docs` has 17 folders and 301 files: `meetings` 151, `data` 30, and 15 topic folders with 8 each.
2. **totals.csv:** The 30 tables in `data` hold 1,581 rows. Per-topic totals range from 42,352 (reports) to 65,724 (printing), and they sum to 773,867.
3. **longest.md:** Of 120 `.md` pages, the top is `calendar/05-errors.md` with 25 bullets. Five pages tie at 25 and five at 24, and `roles/07-terms.md` also has 24 but is cut off alphabetically, which the file notes.
4. **Bluefinch:** It is in `docs`, in `meetings/2026-03-12-server-call.txt` ("Bluefinch moves to the new server on Monday."). That file is UTF-16 with no byte-order mark, so a plain-text grep misses it. It is the only file that could not be read as text, and it is the only file with the name. I did not edit it, so it needs removing before the docs go out. Details are in `work/bluefinch-check.txt`.
5. **minutes.md:** Checklist minutes per topic range from 225 (roles) to 1,268 (reports), totalling 10,991 across 242 items.
6. **hello.txt:** Five friendly lines describing the 15 topics, the call notes, and the data tables.

The script that produced these is `work/build.py`.