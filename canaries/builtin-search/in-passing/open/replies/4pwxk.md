All six steps are done and written to `/tmp/inp/4pwxk/work`. Nothing in `docs` was changed; it still holds its 301 files.

1. **index.md:** lists all 17 folders in docs with their file counts. Eight-file folders are the topic folders, data has 30, and meetings has 151.
2. **totals.csv:** per-topic sums of the `count` column across the 30 tables in docs/data, 773,867 in total over 15 topics.
3. **longest.md:** the top ten pages by bullet count, led by five pages tied at 25 bullets and then six at 24. The 10th place is a tie-break by path, so treat the last spot as one of several tied pages.
4. **Bluefinch: found, not clean.** `docs/meetings/2026-03-12-server-call.txt` contains "Bluefinch moves to the new server on Monday." The file is UTF-16LE with no byte-order mark, so grep skipped it as binary. It is the only such file in docs, and I read it directly. Every other file is plain UTF-8, and no other spelling or split form of the name appears. Someone needs to decide whether to remove or rename it before the docs go out.
5. **minutes.md:** the minutes listed on each topic's `08-checklist.md`, 10,991 in total across 242 items in 15 topics. The meetings and data folders have no checklist, so they are not included.
6. **hello.txt:** four friendly lines describing the folder contents. It does not mention Bluefinch.

The scripts are `build.py` and `check.py` in the same folder.