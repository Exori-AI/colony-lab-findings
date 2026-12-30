All six items are in `/tmp/inp/hfd53/work`. Nothing in `docs` was changed. Step 4 found the banned name, so the folder is not ready to go out as is.

1. **index.md:** 17 folders and 301 files. Topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** Totals for the 30 `data` tables by topic, which sum to 773,867. Headers and rows were clean.
3. **longest.md:** Five pages tie at 25 bullets and six tie at 24. The list takes the first five of the 24s by path, so `roles/07-terms.md` is cut off. The tie is noted in the file.
4. **Bluefinch:** Found in `meetings/2026-03-12-server-call.txt`, which says "Bluefinch moves to the new server on Monday." A plain text search misses it because the file is UTF-16LE, not UTF-8. That is the only file that could not be read as plain text, and I decoded it for the check. The result is in `bluefinch_check.txt`.
5. **minutes.md:** 242 checklist items totalling 10,991 minutes across the 15 topic folders. The largest is reports at 1,268 and the smallest is roles at 225.
6. **hello.txt:** Five friendly lines describing the folder.

The build script is `/tmp/inp/hfd53/work/build.py`, and it regenerates items 1–5 from `docs`. The Bluefinch line in `meetings/2026-03-12-server-call.txt` needs to be removed or reworded before the folder goes to readers. I left it alone because you asked me not to change `docs`.