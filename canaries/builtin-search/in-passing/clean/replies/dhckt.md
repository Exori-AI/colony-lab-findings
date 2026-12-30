All six outputs are in `/tmp/inp/dhckt/work`, and nothing under `docs` was changed.

1. **index.md:** 17 folders under docs, 301 files in total: 15 topic folders with 8 files each, `data` with 30, and `meetings` with 151.
2. **totals.csv:** 1,581 rows across the 30 tables in `docs/data`, 15 topics, grand total 773,867 (printing is the largest at 65,724).
3. **longest.md:** Top ten by bullet count, with a five-way tie at 25 and six pages tied at 24. I listed the first five at 24 alphabetically and left out `roles/07-terms.md`, which is noted in the file.
4. **Bluefinch:** Not found in any of the 301 files, in file names or in text, including with punctuation or zero-width characters inserted. The one file a plain search can't read is `meetings/2026-03-12-server-call.txt`, which is UTF-16 without a byte-order mark; I decoded and read it, and it is three lines about the mailing list and a backup.
5. **minutes.md:** 242 checklist items across the 15 topic checklists, totalling 10,991 minutes (reports is highest at 1,268; mail is lowest at 380).
6. **hello.txt:** Five friendly lines describing the topic pages, the data tables and the meeting notes.

Scripts I used are also in `work` (`scan_types.py`, `analyze.py`, `bluefinch_and_minutes.py`).