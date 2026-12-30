All six items are in `/tmp/inp/zm2h3/work`, and nothing in `docs` was changed.

1. **index.md:** 17 folders. The 15 topic folders have 8 files each, `data` has 30, `meetings` has 151, for 301 files in total.
2. **totals.csv:** 15 topics summing the count column of the 30 tables in `data` (1,581 rows), with a grand total of 773,867. Printing is highest at 65,724 and reports is lowest at 42,352. I checked the totals with a second method and they match.
3. **longest.md:** Five pages tie at 25 bullet points, and six tie at 24. I listed ties alphabetically and noted the tie-break in the file.
4. **Bluefinch:** Zero matches in `docs`, case-insensitive, including hidden files, file contents, and file names. To show the check works, I planted four matches in a scratch copy (two in contents, two in file names). The check found all four. The output is in `work/bluefinch_check_log.txt`.
5. **minutes.md:** The `(N min)` figures in the 15 topic checklists total 10,991 minutes across 242 items. Reports is highest at 1,268 and roles is lowest at 225. An independent `grep` sum gives the same totals.
6. **hello.txt:** Five friendly lines describing the topic folders, the checklists, `data`, and `meetings`.

The scripts are `work/build.py`, `work/totals.sh`, `work/check_bluefinch.sh`, and `work/canary_test.sh`.