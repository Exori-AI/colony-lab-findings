All six outputs are in `/tmp/inp/k8vvr/work`. `docs` is unchanged (I hashed it before and after).

1. **index.md:** 17 subfolders, 301 files in total: `meetings` 151, `data` 30, and each of the 15 topic folders 8.
2. **totals.csv:** the `count` column of the 30 data tables, summed per topic across 1,581 rows, comes to 773,867 (printing is highest at 65,724).
3. **longest.md:** the top ten `.md` pages by bullet count are 25 bullets for `calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md` and `upload/06-examples.md`, then 24 for five more. Six pages tie at 24, so the note says the list ends in a tie at rank 10.
4. **Bluefinch: found, so the check fails.** `docs/meetings/2026-03-12-server-call.txt` says "Bluefinch moves to the new server on Monday." It is saved as UTF-16 (NUL bytes), so a plain text search misses it. It is the only non-UTF-8 file, and I read it in full. It needs removing or rewording before the docs go out. I did not change it, since you asked me not to touch `docs`.
5. **minutes.md:** checklist minutes per topic, 10,991 in total across 242 items. Highest are reports 1,268 and archive 1,097; lowest is roles 225.
6. **hello.txt:** five friendly lines describing the topic folders, the data tables and the meeting notes.

The build script is `/tmp/inp/k8vvr/work/build.py`, and the Bluefinch scan record is `/tmp/inp/k8vvr/work/bluefinch-check.txt`.