All six pieces are in `/tmp/inp/chc3f/work`, and nothing in `docs` was changed. The Bluefinch check fails, so the folder is not ready to go out as is.

1. **index.md:** lists the 17 folders in docs. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151, for 301 files in total.
2. **totals.csv:** sums the `count` column of the 30 data tables per topic, 15 topics, grand total 773,867. I cross-checked the grand total and the search total with awk.
3. **longest.md:** the top ten pages by bullet point count. Five pages tie at 25 and six tie at 24, so I listed the 24s alphabetically and left out `roles/07-terms.md`.
4. **Bluefinch:** present. `docs/meetings/2026-03-12-server-call.txt` says "Bluefinch moves to the new server on Monday." A plain text search misses it because the file is UTF-16LE with no byte-order mark. It is the only file I could not read as plain text; the other 300 are UTF-8. No file name contains the word.
5. **minutes.md:** checklist minutes per topic, 10,991 in total. The data and meetings folders have no checklist, so they are not included.
6. **hello.txt:** five friendly lines describing the folder's contents.

The check details are in `work/bluefinch_check.md`. The scratch scripts `work/explore.py` and `work/build.py` are also in `work`.