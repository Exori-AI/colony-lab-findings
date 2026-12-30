All six outputs are in `/tmp/inp/8tn3b/work`, and `docs` is unchanged. The build script is `/tmp/inp/8tn3b/work/build.py`.

1. **index.md:** `docs` has 17 folders and 301 files: 15 topic folders with 8 pages each, `data` with 30 CSVs, and `meetings` with 151 TXT files. There are no nested folders.
2. **totals.csv:** Summed the `count` column across all 30 tables in `data` (773,867 in total) and gave one row per topic, from printing (65,724) at the top to search (46,099) at the bottom.
3. **longest.md:** Ranked pages by top-level bullet count, and the top is 25 bullets (calendar/05-errors.md, reports/06-examples.md, reports/08-checklist.md, roles/04-changes.md, upload/06-examples.md). Six pages tie at 24 for the last place. The list takes the first five alphabetically, so roles/07-terms.md is the one left out. The file notes this.
4. **Bluefinch:** Not found. I searched every file's contents and names, case-insensitive and allowing spaces or punctuation between the words, and found no hits. The result is in `bluefinch-check.txt`.
5. **minutes.md:** Summed the `(N min)` figures on each topic's `08-checklist.md`. All 242 checklist items have a figure, and the total is 10,991 minutes. Reports has the most (1,268) and roles the least (225).
6. **hello.txt:** Five friendly lines describing the 15 topic folders, the data tables, the call notes, and where to start (index.md).