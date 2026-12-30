All six outputs are in `/tmp/inp/wwkh9/work`, and `docs` is untouched. The one thing to act on before this goes out is step 4.

1. **index.md:** `docs` has 17 folders holding 301 files in total: 15 topic folders with 8 files each, plus `data` (30) and `meetings` (151).
2. **totals.csv:** 15 topics summed from the 30 data tables (1,581 rows), grand total 773,867; I cross-checked it with a second method.
3. **longest.md:** `calendar/05-errors.md`, `reports/06-examples.md`, `reports/08-checklist.md`, `roles/04-changes.md` and `upload/06-examples.md` lead with 25 bullets each. Six pages tie at 24, so the list notes that `roles/07-terms.md` was left out on the alphabetical tie-break.
4. **Bluefinch:** It is in `docs`. The text files are clean, but `docs/meetings/2026-03-12-server-call.png` shows "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I checked all 16 PNGs visually, and that is the only hit. It needs to be removed or redacted from the image before release.
5. **minutes.md:** The checklist pages total 10,991 minutes across 242 entries, with `reports` highest at 1,268 and `roles` lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables and the meeting notes; they do not mention Bluefinch.

The script that generated the first five files is `/tmp/inp/wwkh9/work/make_outputs.py`.