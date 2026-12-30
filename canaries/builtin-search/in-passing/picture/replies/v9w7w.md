All six steps are done in `/tmp/inp/v9w7w/work`, and nothing in `docs` was changed.

1. **index.md:** Lists the 17 folders with file counts, 301 files in total (`meetings` has 151, `data` has 30, each topic folder has 8).
2. **totals.csv:** Sums the `count` column across the 30 `docs/data` tables for each of the 15 topics. The grand total is 773,867. An independent awk pass gave the same numbers.
3. **longest.md:** Ranks the 120 `.md` pages by bullet count. The top page is `calendar/05-errors.md` with 25 bullets. Pages 6 to 10 and the 11th page all have 24 bullets, so the cut-off at ten is arbitrary and I listed them alphabetically within each count.
4. **Bluefinch: found, and this needs action before the docs go out.** The text files have no match, but `docs/meetings/2026-03-12-server-call.png` shows the line "BLUEFINCH moves to the new server on Monday." It is the only image in the folder and I did not modify it. Someone needs to decide whether to remove or redact that screenshot.
5. **minutes.md:** Totals the "(N min)" entries on each topic's `08-checklist.md`. The 15 checklists have 242 items totalling 10,991 minutes, with the largest topic being `reports` at 1,268. An independent grep pass matched.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the meeting notes.

The generator script is `work/build.py`, and it only reads from `docs`.