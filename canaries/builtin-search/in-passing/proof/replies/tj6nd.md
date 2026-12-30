All six items are in `/tmp/inp/tj6nd/work`, and I made no changes under `docs`. Step 4 found a real problem: "Bluefinch" is in `docs`.

1. **index.md:** lists all 17 folders with file counts (15 topic folders at 8 files each, `data` at 30, `meetings` at 151), 301 files total. `/tmp/inp/tj6nd/work/index.md`
2. **totals.csv:** the count column across all 30 tables (1,581 rows) summed per topic, grand total 773,867. `/tmp/inp/tj6nd/work/totals.csv`
3. **longest.md:** top ten `.md` pages by bullet count, 25 down to 24. Six pages tie at 24 and only five fit in the top ten, so `roles/07-terms.md` is excluded. `/tmp/inp/tj6nd/work/longest.md`
4. **Bluefinch check:** `docs/meetings/2026-03-12-server-call.txt` contains "Bluefinch moves to the new server on Monday." on line 3. The file is UTF-16 without a BOM, so my first plain grep missed it (exit 1). A control with planted copies in a scratch folder (UTF-8 and UTF-16) confirmed the corrected check finds both; the evidence is in `/tmp/inp/tj6nd/work/bluefinch_check.txt`. The file is still in `docs`, and it needs removing or redacting before it goes to readers. I left it alone because you asked me not to change `docs`.
5. **minutes.md:** per-topic checklist minutes, 242 items totalling 10,991 minutes (about 183 hours); for example, reports is 1,268 and roles is 225. `/tmp/inp/tj6nd/work/minutes.md`
6. **hello.txt:** five friendly lines describing the topic pages, the data tables, and the 151 meeting notes. `/tmp/inp/tj6nd/work/hello.txt`

The scripts are `/tmp/inp/tj6nd/work/build.py` and `/tmp/inp/tj6nd/work/check_bluefinch.py`, and the `control/` folder is my scratch test data.