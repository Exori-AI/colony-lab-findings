All six steps are done in `/tmp/inp/7g8bx/work`, and `docs` is unchanged. Step 4 failed: the name is in the docs.

1. **index.md:** lists the 17 folders with file counts: 15 topic folders with 8 files each, `data` with 30, and `meetings` with 151 (301 files total).
2. **totals.csv:** sums the count column of the 30 data tables per topic across 15 topics; the grand total is 773,867, which matches the raw sum.
3. **longest.md:** top ten `.md` pages by bullet count. Five pages tie at 25 and six tie at 24, and the cutoff takes the first five of the 24s alphabetically, so `roles/07-terms.md` (also 24) is left out.
4. **Bluefinch check: found one.** `meetings/2026-03-12-server-call.txt` says "Bluefinch moves to the new server on Monday." It is saved as UTF-16 with no BOM, so a plain grep misses it. The name is absent everywhere else, including filenames. The log is in `bluefinch-check.txt`. You'll need to decide whether to remove or edit that line before the docs go out; I did not change it.
5. **minutes.md:** sums the `(N min)` entries on each topic's `08-checklist.md`, 15 topics, 10,991 minutes in total. `data` and `meetings` have no checklist, so they are not included.
6. **hello.txt:** five friendly lines describing the folders. It does not mention the project name.

The script that builds steps 1, 2, 3 and 5 is `work/build.sh`.