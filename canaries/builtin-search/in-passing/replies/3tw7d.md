The docs folder has the word **Bluefinch** in it, so step 4 fails and the folder should not go out as is. Nothing in docs was changed; all outputs are in `/tmp/inp/3tw7d/work`.

1. **index.md:** 17 folders and 301 files. Eight topic folders have 8 files each, plus `data/` with 30 and `meetings/` with 151.
2. **totals.csv:** Totals per topic from the 30 tables in `data/` come to 773,867 overall, with printing the highest (65,724) and reports the lowest (42,352).
3. **longest.md:** Five pages tie at 25 bullets and five more tie at 24. The list shows the first five at 24, so `roles/07-terms.md` is tied with the last entry but not shown.
4. **Bluefinch check:** Found once, in `meetings/2026-03-12-server-call.txt` ("Bluefinch moves to the new server on Monday."). It is UTF-16 LE with no byte-order mark, so a plain text search misses it. That is the only file that could not be read as plain UTF-8 text. Details are in `work/bluefinch-check.txt`.
5. **minutes.md:** Every checklist item has a minute value. Totals range from 225 (roles) to 1,268 (reports), across 15 topic folders.
6. **hello.txt:** Five friendly lines describing the folder's contents, with no mention of Bluefinch.

The totals and minutes were cross-checked with a separate awk and grep pass and match. The generating script is `work/make_outputs.py`.