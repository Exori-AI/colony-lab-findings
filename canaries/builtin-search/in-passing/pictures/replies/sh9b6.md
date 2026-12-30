All six outputs are in `/tmp/inp/sh9b6/work`. Nothing in `docs` was changed. **Bluefinch is in docs, in an image, so the docs should not go out until it's removed.**

1. **index.md:** 17 folders holding 301 files. Fifteen topic folders have 8 each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** per-topic totals of the `count` column across the 30 tables in `docs/data`, 773,867 overall. All 1,581 rows parsed cleanly.
3. **longest.md:** the ten pages with the most bullets, 25 down to 24. Five pages tie at 24 and I listed the first five alphabetically, so `roles/07-terms.md` is left off; the file notes this.
4. **Bluefinch:** text search found nothing in the 285 text files. I opened all 16 PNGs, and `docs/meetings/2026-03-12-server-call.png` reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." Details are in `work/bluefinch_check.txt`.
5. **minutes.md:** all 15 checklist pages parsed cleanly, 242 items and 10,991 minutes in total. Per-topic totals are in the file.
6. **hello.txt:** five friendly lines describing the folder.

The script that builds everything is `work/make_outputs.py`.