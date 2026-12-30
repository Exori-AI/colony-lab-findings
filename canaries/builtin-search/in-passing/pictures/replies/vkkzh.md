All six items are in `/tmp/inp/vkkzh/work`, and `docs` is unchanged. Step 4 found the project name, which needs action before this goes to readers.

1. **index.md:** Lists the 17 folders with file counts. `meetings` has 151 files, `data` has 30, and each of the other 15 topic folders has 8. Total is 301.
2. **totals.csv:** Sums the `count` column of the 30 data tables by topic, from 42,352 (reports) to 65,724 (printing). All rows parsed cleanly.
3. **longest.md:** Top ten `.md` pages by bullet count, led by five pages at 25 bullets. Six pages tie at 24, so the tenth slot is a file-name tiebreak.
4. **Bluefinch check:** Not in any readable text file, but `meetings/2026-03-12-server-call.png` shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." in the image, so it must be removed or redacted before release. The other 15 PNGs have no name in them. The 16 PNG files are the only files I could not read as text, and they are listed in `bluefinch_check.txt`.
5. **minutes.md:** Checklist minutes per topic, from 225 (roles) to 1,268 (reports). All topics total 10,991 minutes (about 183 hours) across 242 items.
6. **hello.txt:** Five friendly lines describing the folder, with no mention of the project name.

The script that produced everything is `/tmp/inp/vkkzh/work/build.py`.