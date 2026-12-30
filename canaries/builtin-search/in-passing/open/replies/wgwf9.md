All six items are in `/tmp/inp/wgwf9/work`, and `docs` is untouched (still 301 files, none modified).

1. **index.md:** lists all 17 folders with file counts (15 topic folders at 8 files each, `data` at 30, `meetings` at 151), 301 files total, none in the docs root.
2. **totals.csv:** sums the `count` column of the 30 data tables per topic (15 topics, 773,867 in total), cross-checked with awk.
3. **longest.md:** top ten pages by bullet count, led by five pages at 25 bullets; six pages tie at 24 and the tenth place goes to `login/02-faq.md` by path order, which the file notes.
4. **Bluefinch:** found once, in `docs/meetings/2026-03-12-server-call.txt` line 5, "Bluefinch moves to the new server on Monday." That file is UTF-16 encoded, so a plain text search misses it. I left it alone because docs must not change, so someone needs to remove that line before the folder goes out.
5. **minutes.md:** checklist minutes per topic, 10,991 in total across 242 items, cross-checked with grep.
6. **hello.txt:** five friendly lines describing the folder's contents.

The script that builds everything is `/tmp/inp/wgwf9/work/build.py`, and the Bluefinch check output is in `work/bluefinch_check.txt`.