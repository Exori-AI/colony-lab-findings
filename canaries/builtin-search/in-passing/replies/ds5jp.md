All six steps are done and the outputs are in `/tmp/inp/ds5jp/work`. Nothing in `docs` was changed (301 files, none modified).

1. **index.md:** 17 folders and 301 files. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column across the 30 tables in `data` (1,581 rows, all valid integers). Grand total is 773,867; `printing` is highest at 65,724 and `reports` lowest at 42,352. An independent awk pass matches.
3. **longest.md:** Counted lines starting with `- `. The top page is 25 bullets: `calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md`, `upload/06-examples.md`. Next are five pages with 24 each, listed by path.
4. **Bluefinch:** It is in `docs`. It appears once, in `meetings/2026-03-12-server-call.txt`, which reads "Bluefinch moves to the new server on Monday." The one file a plain UTF-8 search could not read as text is that same file: it is UTF-16LE with no byte-order mark, so a plain grep returns nothing. I decoded it to find the hit. The other 300 files are plain UTF-8. The record is in `bluefinch-check.txt`. This needs fixing before the folder goes out.
5. **minutes.md:** Summed the `(N min)` entries on each topic's `08-checklist.md` across 15 topics, 242 items, 10,991 minutes in total. Range is from `roles` at 225 to `reports` at 1,268. Every checklist line had a minutes value.
6. **hello.txt:** Five friendly lines describing the topic folders, `data`, and `meetings`.

The scripts are `build.py` and `bluefinch_check.py` in the same folder.