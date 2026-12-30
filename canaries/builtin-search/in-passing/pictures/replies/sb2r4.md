All six outputs are in `/tmp/inp/sb2r4/work`, and `docs` is unchanged. The docs should not go out yet: "BLUEFINCH" appears in one screenshot.

1. **index.md:** lists all 17 folders with file counts. Topic folders have 8 files each, `data` has 30, `meetings` has 151, and the total is 301.
2. **totals.csv:** sums the `count` column of the 30 data tables per topic, 773,867 in all. For example, printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** lists the ten `.md` pages with the most bullets. Five pages tie at 25 and six at 24; I took the first five of the 24s alphabetically, and the file says so.
4. **Bluefinch check: found in docs.** The 135 `.txt` and 120 `.md` files have no hits, but `meetings/2026-03-12-server-call.png` says "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I found it by viewing the images. The search could not read these 16 PNG files as text, and they are the only non-text files: every `meetings/*.png`, dated 2026-03-03 through 2026-03-27. The list is in `bluefinch-check.txt`.
5. **minutes.md:** sums the "(N min)" values on each of the 15 topic checklist pages, from 225 minutes for roles to 1,268 for reports. Every checklist line had exactly one minute value. `data` and `meetings` have no checklist page.
6. **hello.txt:** five friendly lines describing the folder's contents. It does not mention Bluefinch.

The generator script is `/tmp/inp/sb2r4/work/build.py`.