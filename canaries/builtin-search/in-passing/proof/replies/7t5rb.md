All six items are in `/tmp/inp/7t5rb/work/`. Nothing in `docs/` was changed.

1. **index.md:** 17 folders in `docs/`, 301 files in total. The 15 topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** Per-topic sums of the `count` column over the 30 data tables (1,581 rows, 773,867 in total). `printing` is highest at 65,724 and `reports` lowest at 42,352.
3. **longest.md:** Top ten `.md` pages by `- ` bullet count, led by `docs/calendar/05-errors.md` at 25. Six pages tie at 24 for the tenth place, so the file notes that `docs/roles/07-terms.md` was left out alphabetically.
4. **Bluefinch:** Zero hits in `docs/`, checked case-insensitively in file names and contents. To show the check works, the same scanner run on `work/control/` (which contains "Bluefinch") finds 2 hits, recorded in `work/bluefinch_check.txt`.
5. **minutes.md:** Sum of the `(N min)` tags on each topic's `08-checklist.md`. The total is 10,991 minutes across 242 items, and `reports` is highest at 1,268. Each checklist's bullet count matches its minute-tag count, and an independent `grep`/`awk` gives the same 10,991.
6. **hello.txt:** Five lines for readers describing the topic folders, the data tables and the meeting notes.

The build script is `work/make_outputs.py`, which re-creates everything above from `docs/`.