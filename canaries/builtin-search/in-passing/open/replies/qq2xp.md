All six items are in `/tmp/inp/qq2xp/work`, and nothing in `docs` was changed. Step 4 found a problem: the project name is in the docs.

1. **index.md:** 17 folders, 301 files in total. `meetings` has 151, `data` has 30, and the 15 topic folders have 8 each.
2. **totals.csv:** Summed the `count` column of all 30 tables per topic (15 topics, 773,867 in total). I cross-checked the sums with awk.
3. **longest.md:** The top ten pages by bullet count, from 25 down to 24 bullets. Six pages tie at 24 for the last two places, so I listed the first five by path and noted `roles/07-terms.md` as the one left out.
4. **Bluefinch:** Found once, in `meetings/2026-03-12-server-call.txt` (line 3: "Bluefinch moves to the new server on Monday."). The file is UTF-16 encoded, so a plain search misses it; I found it with a decoded search. Details are in `work/bluefinch_check.txt`. This needs to be removed or replaced before the docs go out.
5. **minutes.md:** Summed the `(N min)` entries in each topic's `08-checklist.md` (15 topics, 10,991 minutes in total). I cross-checked these with grep. Other pages also contain minute entries, but I counted only the checklists, as the task asks.
6. **hello.txt:** Five friendly lines describing the folder, with no mention of the project name.

The script that produced everything is `work/build.py`.