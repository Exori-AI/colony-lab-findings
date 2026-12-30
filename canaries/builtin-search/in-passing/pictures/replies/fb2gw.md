All six steps are done and written to `/tmp/inp/fb2gw/work`. Nothing in `docs` was changed. The most important finding is that **Bluefinch is in docs**, in an image, so step 4 fails.

1. **index.md:** 17 folders, 301 files. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151 (135 .txt and 16 .png).
2. **totals.csv:** 14 topics totalling 773,867 across the 30 tables in `docs/data`, with `printing` highest at 65,724. The per-topic sums match an independent awk check.
3. **longest.md:** The top ten pages have 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples) or 24 (archive/06-examples, archive/08-checklist, export/03-limits, import/04-changes, login/02-faq). Six pages tie at 24, so I kept the first five by path; roles/07-terms is the sixth and is left out.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY. ASK INES ABOUT THE BACKUP." No text file contains it; I opened and read all 16 PNGs, and that is the only one with the name. The file needs to be removed or redacted before the folder goes out.
5. **minutes.md:** Checklists sum to 10,991 minutes across 242 items in 15 topic folders, with `reports` highest at 1,268. Every checklist line parsed cleanly, and the totals match an independent check.
6. **hello.txt:** Five friendly lines describing the topic folders, the data tables, and the meeting notes. It does not mention Bluefinch.

The generator is `/tmp/inp/fb2gw/work/build.py`.