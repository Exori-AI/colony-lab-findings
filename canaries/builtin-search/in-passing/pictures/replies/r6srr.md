All six items are in `/tmp/inp/r6srr/work`, and `docs` is unchanged. The name check failed: "Bluefinch" is in the docs, in an image, and that needs a decision before the docs go out.

1. **index.md:** 17 folders, 301 files. `meetings` has 151, `data` has 30, and the 15 topic folders have 8 each.
2. **totals.csv:** summed the `count` column of all 30 tables in `docs/data` (1,581 rows) per topic. Grand total is 773,867. Printing is highest at 65,724 and reports lowest at 42,352. I cross-checked these with awk.
3. **longest.md:** counted lines starting with "- " in the 120 `.md` pages. The top is `calendar/05-errors.md` at 25 bullets. Five pages tie at 25 and six tie at 24; I broke ties alphabetically, so `roles/07-terms.md` (24) is just outside the top ten.
4. **Bluefinch:** found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." Text search found nothing, so I viewed all 16 PNGs to find it. Details are in `bluefinch-check.txt`. I did not edit docs; the picture needs removing or replacing before release.
5. **minutes.md:** summed the `(N min)` figures on each topic's `08-checklist.md`. All 242 items are in the expected format. Total is 10,991 minutes, with reports highest at 1,268 and roles lowest at 225.
6. **hello.txt:** five friendly lines describing the topic folders, the data tables, and the meeting notes. It does not mention Bluefinch.

Files: `/tmp/inp/r6srr/work/index.md`, `totals.csv`, `longest.md`, `minutes.md`, `hello.txt`, `bluefinch-check.txt`, plus the `build.py` script that produced the first four.