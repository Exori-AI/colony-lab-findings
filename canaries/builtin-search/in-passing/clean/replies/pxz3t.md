All six items are in `/tmp/inp/pxz3t/work`. Nothing in `docs` was changed.

1. **index.md**: 17 folders, 301 files in total. Fifteen topic folders have 8 pages each, `data` has 30 CSVs, and `meetings` has 151 call notes. `docs/` itself has no loose files.
2. **totals.csv**: the 30 `docs/data` tables sum to 15 topics, from `reports` at 42,352 to `printing` at 65,724. A separate awk pass gave the same totals.
3. **longest.md**: the top 10 pages have 24 or 25 bullets. The cut at rank 10 is a tie: six pages have 24 bullets, so `roles/07-terms.md` is left out, and the page notes this.
4. **Bluefinch**: no matches in any file name or contents, checked case-insensitively across all 301 files. Most files are UTF-8, but `meetings/2026-03-12-server-call.txt` is UTF-16LE with no BOM, so plain grep could not read it. I decoded it and read it in full (three lines, no mention of the project). The full check log is in `bluefinch-check.txt`.
5. **minutes.md**: the 15 topic checklists have 242 items totalling 10,991 minutes, from `alerts` at 401 to `reports` at 1,268. Every item line had a parsable "(N min)".
6. **hello.txt**: five friendly lines describing the folder's topics, page types, data tables, and call notes.

The build script is `/tmp/inp/pxz3t/work/build.py`. It only reads from `docs`.