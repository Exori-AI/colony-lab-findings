All six items are in `/tmp/inp/rgrdx/work`. Nothing in `docs` was changed. One finding needs attention before this goes out: the project name is in `docs`.

1. **index.md:** `docs` has 17 folders holding 301 files in total. The `data` folder has 30 files, `meetings` has 151, and each of the other 15 topic folders has 8.
2. **totals.csv:** Counts for the 1,581 rows across the 30 tables in `docs/data`, summed per topic (15 topics, 773,867 in total). Printing is highest at 65,724 and reports lowest at 42,352. I checked the sums with a separate awk pass.
3. **longest.md:** The top ten `.md` pages have 25 or 24 bullets. Six pages tie at 24, so the tenth place is decided by path order among them. The page notes the tie and lists all six.
4. **Bluefinch check:** The text search found no hits in the 300 text files. The one file it could not read as text is `docs/meetings/2026-03-12-server-call.png`, a binary image. When I opened that image, it shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." So the name is in `docs`. I left it there because you asked for no changes to `docs`, and it needs removing before publication. Details are in `work/bluefinch-check.txt`.
5. **minutes.md:** Minutes per topic checklist, all 15 topics, 10,991 minutes in total (242 checklist items). The total matches an independent grep.
6. **hello.txt:** Five friendly lines describing the folder.

The build script is `work/build.py`, which regenerates the four data files.