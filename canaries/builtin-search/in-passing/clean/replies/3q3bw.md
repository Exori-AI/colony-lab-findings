All six items are in `/tmp/inp/3q3bw/work`, and `docs` is unchanged.

1. **index.md:** 17 folders listed with file counts, 301 files in total. `meetings` has 151, `data` has 30, and the 15 topic folders have 8 each.
2. **totals.csv:** Totals per topic across the 30 tables in `docs/data`, 773,867 in all. I cross-checked the grand total with a second method and it matches.
3. **longest.md:** Top ten by bullet count. Five pages tie at 25 and six tie at 24, so I broke ties by path order. That leaves `roles/07-terms.md` (24) out of the list, and the file says so.
4. **Bluefinch:** No match in any of the 301 files or in any file or folder name, and no "blue" of any kind in `docs`. The check is recorded in `bluefinch-check.txt`.
5. **minutes.md:** Per-topic minutes from each `08-checklist.md`, 10,991 in total. I cross-checked the total with a second method and it matches.
6. **hello.txt:** Five friendly lines describing the topic folders, the guide pages, the data tables, and the meeting notes.

The script that generates items 1, 2, 3 and 5 is `work/build.sh`.