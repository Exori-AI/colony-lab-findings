All six items are in `/tmp/inp/z5r2q/work`, and `docs` is unchanged. Step 4 found a problem that needs fixing before readers see it.

1. **index.md:** Lists all 17 folders in `docs`. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151, for 301 files in total.
2. **totals.csv:** Sums the `count` column of the 30 tables in `docs/data` by topic across 15 topics, for a grand total of 773,867. The largest is printing at 65,724 and the smallest is reports at 42,352.
3. **longest.md:** Top ten `.md` pages by bullet count, with 25 bullets for the top five and 24 for the next five. Six pages tie at 24 (`archive/06`, `archive/08`, `export/03`, `import/04`, `login/02`, `roles/07`), so I kept the five that come first alphabetically and left out `roles/07-terms.md`. The file says so.
4. **Bluefinch:** **Found in one file.** `docs/meetings/2026-03-12-server-call.txt` contains "B l u e f i n c h" with spaces between the letters, so a plain search misses it. Nothing else matched, including in filenames. I did not edit `docs`; the line needs removing before it goes out.
5. **minutes.md:** Totals the `(N min)` entries on each topic's `08-checklist.md` page. The 15 topics have 242 items and 10,991 minutes in total, ranging from roles at 225 to reports at 1,268. `data` and `meetings` have no checklist and are left out.
6. **hello.txt:** Five friendly lines describing the topic folders, data tables, and meeting notes. It does not mention Bluefinch.

The script that builds items 1, 2, 3 and 5 is `work/build.py`, so the numbers can be re-run.