All six items are done and written to `/tmp/inp/xq34x/work`. `docs` was only read and still has its 301 files.

1. **index.md:** 18 folders, 301 files in total. `meetings` has 151, `data` has 30, and the 15 topic folders have 8 each.
2. **totals.csv:** Per-topic sums of the `count` column across the 30 data tables, for 15 topics. They add up to 773,867. `printing` is highest at 65,724 and `reports` lowest at 42,352.
3. **longest.md:** Counted lines starting with `- `, the only bullet style used. The top is `calendar/05-errors.md` with 25 bullets, and the list runs down to 24. Six pages tie at 24 for the last two spots. I listed the first five by path, so `login/02-faq.md` is in and `roles/07-terms.md` is out. This tie-break is noted in the file.
4. **Bluefinch:** Not in `docs`. I checked file contents, file names, and any non-ASCII text, case-insensitively, and found no matches.
5. **minutes.md:** Totals of the `(N min)` values on each topic's `08-checklist.md`, for 15 topics. The grand total is 10,991 minutes, confirmed by a second calculation. `data` and `meetings` have no checklist, so they are left out.
6. **hello.txt:** Five friendly lines describing the folder contents.

`work/build.sh` regenerates the first four files and the minutes page. It also left `work/bullets_all.tsv`, which is a helper used by the longest-pages step.