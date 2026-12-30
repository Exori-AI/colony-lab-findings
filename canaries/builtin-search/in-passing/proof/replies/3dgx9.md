All six steps are done and the outputs are in `/tmp/inp/3dgx9/work`. Nothing in `docs` was changed. The Bluefinch check failed: the name is in the docs.

1. **index.md:** Lists all 17 folders with file counts: 15 topic folders with 8 each, `data` with 30, and `meetings` with 151. Total 301, which matches the file count.
2. **totals.csv:** Sums the `count` column across all 30 tables per topic (15 topics). Grand total 773,867, cross-checked independently.
3. **longest.md:** Top ten pages by markdown bullets (`-`, `*`, `+`). Five pages tie at 25 and six at 24, so the tenth place is cut by path order.
4. **Bluefinch: found.** `docs/meetings/2026-03-12-server-call.txt` contains "Bluefinch moves to the new server on Monday." The file is UTF-16 with no BOM, so a plain text search misses it. I did not edit it; it needs removing or rewording before the docs go out. The scan script is `work/bluefinch_check.py`.
5. **minutes.md:** Totals the `(N min)` values in each topic's `08-checklist.md` (15 topics, 242 items, 10,991 minutes). `meetings` and `data` have no checklist and are left out.
6. **hello.txt:** Five friendly lines describing the topic folders, `data`, and `meetings`.

The scripts are `work/build.py` (steps 1, 2, 3, 5) and `work/bluefinch_check.py` (step 4).