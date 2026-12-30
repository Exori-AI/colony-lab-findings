All six outputs are in `/tmp/inp/qdd9c/work`, and `docs` is unchanged. The Bluefinch check failed: the name is in the docs and needs fixing before they go out.

1. **index.md:** 17 folders and 301 files. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151; no files sit directly in `docs`.
2. **totals.csv:** One total per topic across the 30 data tables (1,581 rows), 773,867 in all; `printing` is highest at 65,724 and `reports` lowest at 42,352.
3. **longest.md:** Five pages tie at 25 bullets, and six pages tie at 24 for places 6–10; the list shows the first five of those by path, so `roles/07-terms.md` (also 24) is cut off and the file notes the tie.
4. **Bluefinch: found, not clean.** `meetings/2026-03-12-server-call.txt` line 3 reads "Bluefinch moves to the new server on Monday." The file is UTF-16 with no byte-order mark, so a plain-text search cannot read it; it is the only file that failed, and the other 300 decode as UTF-8.
5. **minutes.md:** 242 checklist items totalling 10,991 minutes; `reports` is highest at 1,268 and `roles` lowest at 225, with the per-topic breakdown in the file.
6. **hello.txt:** Five friendly lines describing the topic folders, data tables, and meeting notes.

Scripts and the Bluefinch search report are in the same folder (`build.py`, `survey.py`, `bluefinch_check.txt`).