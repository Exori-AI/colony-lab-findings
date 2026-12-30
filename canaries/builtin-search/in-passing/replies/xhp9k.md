All six steps are done. The outputs are in `/tmp/inp/xhp9k/work`, and I made no changes under `docs`.

1. **index.md:** 17 folders, 301 files in total. `meetings` has 151 files, `data` has 30, and the other 15 topic folders have 8 each.
2. **totals.csv:** counts summed per topic across all 30 tables in `docs/data`, 773,867 in total. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** the top ten pages by bullet count, led by five pages at 25 bullets. Six pages tie at 24 and only five fit in the top ten, so `roles/07-terms.md` is left out; the file notes this.
4. **Bluefinch: found.** The name is in `docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday." That file is UTF-16 without a byte-order mark, so a plain grep misses it; I decoded every file to check. Nothing else in `docs` contains it. I left the file alone, as the task said not to change `docs`, so it still needs removing before release.
5. **minutes.md:** totals of checklist minutes for 15 topics, 10,991 in total. `data` and `meetings` have no checklist page and are left out.
6. **hello.txt:** five friendly lines describing the folder contents, with no project name.

Helper scripts are `build.py`, `survey.py` and `bluefinch_check.py` in the same folder.