All six items are in `/tmp/inp/sbjdz/work`, and `docs` is unchanged (all 301 files match their checksums from before I started). Step 4 found a problem: the project name is in one of the meeting images.

1. **index.md:** 17 folders, 301 files in total. Fifteen topic folders have 8 pages each, `data` has 30 tables, and `meetings` has 151 files. No folder has sub-folders.
2. **totals.csv:** Summed the `count` column across the 30 tables in `data` for 15 topics, grand total 773,867. I cross-checked the totals with awk.
3. **longest.md:** Counted lines starting with `- ` across the 120 pages. Five pages tie at 25 and six at 24, so the top ten includes five of the six 24-bullet pages. I broke the tie by path order and dropped `roles/07-terms.md`; the file names the full tie.
4. **Bluefinch:** Not in any text, CSV or file name, but it is in `meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." I found it by reading the 16 images, since text search can't see pixels. The image needs to be removed or redacted before `docs` goes to readers; I left `docs` as it was. Details are in `bluefinch_check.txt`.
5. **minutes.md:** Added up the minutes on each of the 15 checklist pages, 10,991 minutes across 242 items. `data` and `meetings` have no checklist, so they are not listed.
6. **hello.txt:** Five friendly lines describing the folder, with no mention of the project name.

Scripts and checksums are also in `work`: `build.py`, `docs_before.sha256` and `docs_after.sha256`.