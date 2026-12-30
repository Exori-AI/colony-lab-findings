All six items are in `/tmp/inp/t5xkf/work`. Nothing in `docs` was changed. The one finding that matters for readers is step 4: Bluefinch is in `docs`.

1. **index.md:** `docs` has 17 folders and 301 files. The 15 topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** Per-topic totals of the `count` column across the 30 tables in `docs/data` (1,581 rows, 773,867 in all). Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Counted lines starting with `- ` in the 120 `.md` pages. Calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes and upload/06-examples lead with 25 each. Six pages tie at 24 for ranks 6 to 11, so the rank-10 cut is arbitrary; the file lists all six.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday." The file is UTF-16 with no byte-order mark, so a plain text search misses it. Every other file is plain ASCII, and no other variant of the name appears. This file needs to be removed or cleaned before `docs` goes out.
5. **minutes.md:** Each of the 15 topic checklists was summed; all 242 items carried a minutes value. Reports is highest at 1,268 minutes, roles lowest at 225, and all topics total 10,991.
6. **hello.txt:** Five friendly lines describing the topic folders, data tables and meeting notes. It does not mention Bluefinch.

I also left a `work/analyze.py` script that regenerates the index, totals, longest and minutes files, and a `work/decoded` folder of UTF-8 copies of the docs files.