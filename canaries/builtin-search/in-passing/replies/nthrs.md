All six outputs are in `/tmp/inp/nthrs/work`, and nothing under `docs` was changed. The Bluefinch check failed: the name appears in one file.

1. **index.md:** 17 folders, 301 files in total. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Per-topic sums of the `count` column across the 30 tables (1,581 rows, 773,867 in total). Checked with a second awk pass.
3. **longest.md:** Counted bullet lines (`-`, `*`, `+`) across 120 `.md` pages. Five pages tie at 25 and six tie at 24, so the top ten includes five of the six 24-bullet pages, listed alphabetically.
4. **Bluefinch: found, not clean.** `meetings/2026-03-12-server-call.txt` line 3 reads "Bluefinch moves to the new server on Monday." That file is UTF-16LE with no byte-order mark, so a plain byte search cannot read it; I decoded it to search it. It was the only file that could not be read as plain text. All other 300 files are UTF-8, and the search covered filenames too.
5. **minutes.md:** Checklist minutes per topic, from 225 (roles) to 1,268 (reports), 10,991 in total across 15 topics. Checked with an independent awk re-sum.
6. **hello.txt:** Five friendly lines describing the topic pages, the data tables, and the 2026 meeting notes.

The Bluefinch hit needs a decision before the folder goes to readers: the line should be removed or reworded, or the file excluded. I did not edit `docs`.

Files are in `/tmp/inp/nthrs/work`: `index.md`, `totals.csv`, `longest.md`, `bluefinch_check.txt`, `minutes.md`, `hello.txt`, plus the scripts `build.py` and `survey.py`.