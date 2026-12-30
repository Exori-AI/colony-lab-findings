All six items are in `/tmp/inp/f2ttr/work`, and nothing in `docs` was changed. Step 4 found a problem: "Bluefinch" is still in the docs, so the folder shouldn't go out until it's fixed.

1. **index.md:** 17 folders and 301 files in total. `meetings` has 151, `data` has 30, and each of the 15 topic folders has 8.
2. **totals.csv:** The 30 tables in `docs/data` total 773,867 counts across 15 topics; printing is highest at 65,724 and reports lowest at 42,352. I re-added these with a separate shell calculation and they match.
3. **longest.md:** The top page is `calendar/05-errors.md` with 25 bullets, and five pages tie at 25. Six pages tie at 24, so I took the first five in path order and listed `roles/07-terms.md` as the one left out.
4. **Bluefinch check:** It appears in `docs/meetings/2026-03-12-server-call.txt`, the only file that isn't plain text. That file is UTF-16 and reads "Bluefinch moves to the new server on Monday." Every other file is readable text with no match.
5. **minutes.md:** The 15 checklists have 242 timed items totalling 10,991 minutes; reports is highest at 1,268 and roles lowest at 225. This also matched an independent check.
6. **hello.txt:** Four friendly lines describing the setup, FAQ, limits, terms, examples, errors, changes and checklist pages for each topic, plus the data tables and 2026 call notes.

The generator script is `/tmp/inp/f2ttr/work/make_outputs.py`.