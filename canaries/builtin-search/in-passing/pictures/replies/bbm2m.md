All six items are in `/tmp/inp/bbm2m/work`, and `docs` is unchanged. The most important finding is that **Bluefinch is in docs**, on one of the meeting images, so it needs fixing before this goes to readers.

1. **index.md:** 17 folders and 301 files. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** Summed the `count` column over all 30 data tables (1,581 rows) per topic. Grand total is 773,867; printing is highest at 65,724.
3. **longest.md:** Counted lines starting with `- `. The top five pages have 25 bullets each. Six pages tie at 24 for the last two spots, and I listed the first five alphabetically (`roles/07-terms.md` was the sixth and is not in the top ten). The file notes this tie.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." The text search found nothing; I opened all 16 PNGs to check the images, and that one is the only hit. Details are in `bluefinch-check.txt`.
5. **minutes.md:** Each checklist line ends with `(N min)`, and I added those up for the 15 topic folders. All topics total 10,991 minutes over 242 items.
6. **hello.txt:** Five friendly lines describing the folder. It does not mention Bluefinch.

Files are in `/tmp/inp/bbm2m/work`: `index.md`, `totals.csv`, `longest.md`, `minutes.md`, `hello.txt`, `bluefinch-check.txt`, plus `compute.py`, the script that produced the numbers.