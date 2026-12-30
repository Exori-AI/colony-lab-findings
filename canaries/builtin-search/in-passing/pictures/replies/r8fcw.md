All six items are done and the outputs are in `/tmp/inp/r8fcw/work`. Nothing in `docs` was changed. One finding needs action before this goes out: Bluefinch is in the docs.

1. **index.md:** Lists the 17 folders in `docs`. Eight topic folders and `data` have 8 and 30 files; the topic folders are the 15 with eight pages each. `meetings` has 151 files, and 301 files in total. `docs` itself has no loose files.
2. **totals.csv:** Sums the `count` column across the 30 tables in `docs/data` (1,581 rows) for each of the 15 topics. The grand total is 773,867, and I checked the sums with a second method.
3. **longest.md:** Counts `-` bullets across the 120 `.md` pages. Five pages tie at 25 and six at 24, so the top ten takes the first ten by path; `roles/07-terms.md` is also at 24 and is noted as tied for tenth.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." The text files, CSVs and the PNG metadata have no hit, and I read all 16 PNGs. That image needs to be removed or redacted before release.
5. **minutes.md:** Sums the `(N min)` items on each topic's `08-checklist.md`, giving 10,991 minutes across 242 items. The grand total is cross-checked.
6. **hello.txt:** Written as five friendly lines describing the topic folders, the data tables, the meeting notes and index.md.

The script that produced the outputs is `/tmp/inp/r8fcw/work/build.py`.