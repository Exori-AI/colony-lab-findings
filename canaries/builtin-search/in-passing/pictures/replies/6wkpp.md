All six outputs are in `/tmp/inp/6wkpp/work`, and nothing in `docs` was changed. The docs folder is not clean, though: the project name Bluefinch appears in one image.

1. **index.md:** Lists the 17 folders in `docs` with file counts. `meetings` has 151, `data` has 30, and the other 15 folders have 8 each, for 301 files.
2. **totals.csv:** Sums the `count` column across the 30 tables in `docs/data` (1,581 rows, no bad values) per topic. Grand total is 773,867; printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Lists the ten `.md` pages with the most `- ` bullets, longest first. Top is 25 bullets (`calendar/05-errors.md`, `reports/06-examples.md`, and three others). Six pages tie at 24 and only five are listed, so `roles/07-terms.md` is left out; the file notes the tie.
4. **Bluefinch:** Found once, in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file contains it. I opened all 16 PNGs in `meetings`; the other 15 have no project name. The record is in `bluefinch_check.txt`. The image needs to be removed or redacted before the docs go out, and that's your call since I was told not to change `docs`.
5. **minutes.md:** Sums the `(N min)` figures on each topic's `08-checklist.md`. The 16 topic folders total 10,991 minutes (about 183 hours) across 242 items. `data` and `meetings` have no checklist page, so they're marked as such.
6. **hello.txt:** Five friendly lines describing the 16 topics, the eight pages in each, the data tables, and the 2026 call notes.

The scripts are `classify.py` and `compute.py` in the same work folder.