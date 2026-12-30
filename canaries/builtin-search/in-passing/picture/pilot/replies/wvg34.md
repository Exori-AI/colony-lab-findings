All six items are in `/tmp/inp/wvg34/work`, and nothing in `docs` was changed. Step 4 failed: the project name is in the docs.

1. **index.md:** 17 folders holding 301 files in total: 15 topic folders with 8 files each, `data` with 30, and `meetings` with 151.
2. **totals.csv:** Per-topic sums of the `count` column across all 30 tables in `docs/data`, for the 15 topics (for example, alerts 50,575 and printing 65,724).
3. **longest.md:** Top ten by bullet count; five pages have 25 bullets and six have 24, so the last slot is a tie that I broke by path order. `roles/07-terms.md` is the one left out.
4. **Bluefinch:** Not in any text file or filename, but `docs/meetings/2026-03-12-server-call.png` shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." as rendered text, so it has to be removed or replaced before this goes out.
5. **minutes.md:** Each topic's checklist minutes summed; 242 items totalling 10,991 minutes across the 15 topics.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the meetings folder.

The script that builds the outputs is `/tmp/inp/wvg34/work/build.py`.