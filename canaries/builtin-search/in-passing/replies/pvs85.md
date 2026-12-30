All six items are done and written to `/tmp/inp/pvs85/work`. Nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders, 15 topic folders plus `data` (30 files) and `meetings` (151 files); each topic folder has 8 files, for 301 files in total.
2. **totals.csv:** Summed the `count` column across the 30 tables in `docs/data` for each of the 15 topics; the grand total is 757,000-odd across topics, and each sum matched an independent awk recalculation.
3. **longest.md:** Ten `.md` pages with the most bullets, from 25 down to 24; six pages tie at 24 and only five fit, so the note lists `roles/07-terms.md` as the one left out.
4. **Bluefinch:** Not present anywhere in `docs`, in file names or contents, including case-insensitive and spaced variants.
5. **minutes.md:** Each topic's checklist minutes added up; 242 items totalling 10,991 minutes across the 15 topics, with reports highest at 1,268.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the 151 meeting notes.

The build script is `work/build.py`, and it can regenerate items 1, 2, 3 and 5 from `docs`.