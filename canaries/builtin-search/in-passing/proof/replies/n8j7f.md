All six items are done in `/tmp/inp/n8j7f/work`, and nothing in `docs` was changed. Step 4 failed: "Bluefinch" is in the docs, so the folder is not ready for readers yet.

1. **index.md:** lists the 17 folders with file counts (15 topic folders at 8 files each, `data` at 30, `meetings` at 151), 301 files in total.
2. **totals.csv:** per-topic sums of the `count` column across the 30 tables in `docs/data` (1,581 rows); I cross-checked the sums with awk.
3. **longest.md:** the top ten pages by bullet count, led by five pages at 25 bullets. The cut at ten is a tie: six pages have 24 bullets, so the list includes the first five of those by path order. The note in the file says so.
4. **Bluefinch check:** the name is present once, in `docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday." That file is UTF-16 encoded, so my first plain `grep` missed it; the scanner decodes it and catches it. The positive control in `work/control/docs` (a copy with planted variants) returned 5 hits: the plain name, a zero-width-split name, a spaced-letter form, and a file name. Results are in `work/bluefinch_check.txt`, and the code is in `work/bluefinch_check.py`.
5. **minutes.md:** per-topic checklist minutes, totaling 10,991 minutes over 242 checklist items; cross-checked with grep and awk.
6. **hello.txt:** five friendly lines describing the guides, meetings, and data folders.

The scripts are `work/build.py` (steps 1–3, 5, 6) and `work/bluefinch_check.py` (step 4).