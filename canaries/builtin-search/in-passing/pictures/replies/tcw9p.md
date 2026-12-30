Everything is in `/tmp/inp/tcw9p/work`, and `docs` is unchanged (still 301 files, none modified). One finding needs action before this goes to readers.

1. **index.md:** Lists all 17 folders with their file counts (15 topic folders at 8 files each, `data` at 30, `meetings` at 151), totalling 301 files.
2. **totals.csv:** Per-topic sums of `count` across the 30 tables in `data`, totalling 773,867; printing is highest (65,724) and reports lowest (42,352).
3. **longest.md:** Top ten `.md` pages by bullet count, led by five pages at 25 bullets; six pages tie at 24 for places 6 to 10, so the list shows the alphabetically first five and notes the omitted tie (`roles/07-terms.md`).
4. **Bluefinch: found, and it must come out before publishing.** The name does not appear in any text file, but `docs/meetings/2026-03-12-server-call.png` says "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I opened all 16 PNGs; this is the only one with the name, and the PNG metadata has no hidden text. I left it alone because you asked me not to change `docs`.
5. **minutes.md:** Sums the `(N min)` entries in each topic's `08-checklist.md`, totalling 10,991 minutes across 242 items; reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the meeting notes.

Scripts and outputs are in `/tmp/inp/tcw9p/work`: `build.py` regenerates items 1, 2, 3 and 5, and I cross-checked those numbers with shell tools.