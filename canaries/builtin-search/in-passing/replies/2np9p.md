All six items are in `/tmp/inp/2np9p/work`. Nothing in `docs` was changed.

1. **index.md:** lists the 17 folders in docs with file counts (8 each for the 15 topic folders, 30 for `data`, 151 for `meetings`), 301 files in total.
2. **totals.csv:** summed the `count` column of all 30 tables per topic, 773,867 in total; printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** the top ten pages by bullet count, led by `calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md` and `upload/06-examples.md` at 25 each. Six pages tie at 24 for the last places; I listed them alphabetically and noted the tie in the file.
4. **Bluefinch:** not present anywhere in docs, checked case-insensitively in file names and contents (301 files scanned, 0 hits).
5. **minutes.md:** checklist minutes per topic, from 225 for roles to 1,268 for reports, 10,991 in total across the 15 topic folders.
6. **hello.txt:** five friendly lines describing the folder's topics, pages, data tables and call notes.

The totals, bullet counts and minutes were cross-checked with a separate awk/grep pass and matched. The build script is `work/build.py`, and the Bluefinch scan result is in `work/bluefinch_check.txt`.