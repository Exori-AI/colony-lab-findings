All six items are in `/tmp/inp/rsv74/work`, and nothing in `docs` was changed.

1. **index.md:** `docs` has 17 folders holding 301 files: 15 topic folders with 8 pages each (120 .md), `data` with 30 .csv, and `meetings` with 151 .txt. No files sit directly in `docs`.
2. **totals.csv:** The 30 tables in `data` hold 1,581 rows, and the counts sum to 773,867. Per-topic totals run from 42,352 (reports) to 65,724 (printing).
3. **longest.md:** The top bullet count is 25 (five pages), then 24 (six pages). Only five of the six 24-bullet pages fit, so `roles/07-terms.md` is left out and the note says so.
4. **Bluefinch check:** Not found in any of the 301 files or in any file name, using case-insensitive and spacing-tolerant matching. The one file that isn't plain UTF-8, `meetings/2026-03-12-server-call.txt`, is UTF-16 with no byte-order mark. I decoded it and read it in full; it is three lines about moving the mailing list to a new server.
5. **minutes.md:** The 15 checklists hold 242 timed items totalling 10,991 minutes, from 225 (roles) to 1,268 (reports).
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, the meeting notes, and pointing to index.md.

Scripts are in `work/survey.py`, `work/compute.py`, and `work/write_outputs.py`.