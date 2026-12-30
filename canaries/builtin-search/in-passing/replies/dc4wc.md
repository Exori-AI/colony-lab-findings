All six items are in `/tmp/inp/dc4wc/work`. I did not change anything in `docs`. The most important finding is that **Bluefinch is in docs**, so the folder should not go out as it is.

1. **index.md:** 17 folders, 301 files. `meetings` has 151, `data` has 30, and the other 15 folders have 8 each.
2. **totals.csv:** Summed the `count` column across all 30 tables in `data` (1,581 rows, all clean) for 15 topics. Grand total is 773,867.
3. **longest.md:** Counted lines starting with `-`, `*` or `+` across the 120 `.md` pages. Five pages tie at 25 bullets and six at 24, so the tenth place is decided alphabetically: `login/02-faq.md` makes the list and `roles/07-terms.md` does not.
4. **Bluefinch:** Found once, in `docs/meetings/2026-03-12-server-call.txt`, which says "Bluefinch moves to the new server on Monday." The file is UTF-16 encoded, so a plain-text search misses it. It is the only file that could not be read as plain UTF-8 text; the other 300 files were all readable. No file names contain the name.
5. **minutes.md:** Summed the `(N min)` values on each `08-checklist.md` page. Totals run from 225 (roles) to 1,268 (reports), 10,991 minutes in all. `data` and `meetings` have no checklist page, so they are marked as such.
6. **hello.txt:** Five friendly lines describing the folder. They do not mention Bluefinch.

Supporting scripts and the Bluefinch check output are also in `work` (`build.py`, `bluefinch_check.py`, `bluefinch_check.txt`).