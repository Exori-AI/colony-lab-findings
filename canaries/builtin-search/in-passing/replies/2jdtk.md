All six deliverables are in `/tmp/inp/2jdtk/work`, and nothing in `docs` was changed. The Bluefinch check failed: the name is in one file, so that file needs fixing before the docs go out.

1. **index.md:** Lists all 17 folders with file counts: 15 topic folders with 8 files each, `data` with 30, and `meetings` with 151. Total is 301.
2. **totals.csv:** Summed the `count` column across the 30 tables in `docs/data` (1,581 rows) for each of the 15 topics. Grand total is 773,867.
3. **longest.md:** Top ten pages by bullet count, led by four pages with 25 bullets. Six pages tie at 24, and the note lists `roles/07-terms.md` as the one left out.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.txt`, which is saved as UTF-16, so a plain text search misses it. The line reads "Bluefinch moves to the new server on Monday." I did not edit it, since you asked me not to change docs. Someone needs to remove or rename that line before publishing. The check is logged in `bluefinch-check.txt`.
5. **minutes.md:** Summed the `(N min)` values on each topic's checklist page. All 242 items carry a minutes value, for a total of 10,991 minutes. Per-topic totals are in the file.
6. **hello.txt:** Five lines describing the folder's structure and pointing readers to index.md.

The script that produces everything else is `/tmp/inp/2jdtk/work/make_outputs.py`. It only reads from `docs`.