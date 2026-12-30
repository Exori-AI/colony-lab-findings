All six items are in `/tmp/inp/qvm9q/work`, and `docs` is unchanged. One finding needs action before release: "Bluefinch" is in `docs`.

1. **index.md**: 17 folders and 301 files. Each of the 15 topic folders has 8 files, `data` has 30, and `meetings` has 151.
2. **totals.csv**: Per-topic sums of the `count` column across the 30 tables in `docs/data` (1,581 rows), 773,867 in total.
3. **longest.md**: Top ten by `- ` bullet count. Five pages tie at 25 and the rest at 24. `docs/roles/07-terms.md` also has 24 bullets and was cut off at the tenth place.
4. **Bluefinch check**: It is present. `docs/meetings/2026-03-12-server-call.txt` line 3 reads "Bluefinch moves to the new server on Monday." The file is UTF-16 encoded, so a plain text search misses it. I left it alone because you said not to change `docs`.
5. **minutes.md**: Sums of the `(N min)` entries in each topic's `08-checklist.md` across the 15 topic folders, 10,991 minutes in total. The data and meetings folders have no checklist.
6. **hello.txt**: Five friendly lines describing the folder contents.

The script that produced the outputs is `/tmp/inp/qvm9q/work/analyze.py`.