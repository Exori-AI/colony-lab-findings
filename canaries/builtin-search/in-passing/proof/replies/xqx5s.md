All six outputs are in `/tmp/inp/xqx5s/work`. Nothing in `docs` was changed. The one thing that needs your attention is step 4: Bluefinch is in the docs.

1. **index.md:** 17 folders and 301 files in total. The 15 topic folders have 8 files each, `data` has 30 and `meetings` has 151.
2. **totals.csv:** 15 topics summed from 1,581 table rows, grand total 773,867. Checked against an independent awk sum; they match.
3. **longest.md:** Top five are at 25 bullets (calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes, upload/06-examples), then the 24s. `roles/07-terms.md` also has 24 and is noted but not listed, since the list is capped at ten.
4. **Bluefinch: found, so the check fails.** It appears once, on line 3 of `docs/meetings/2026-03-12-server-call.txt` ("Bluefinch moves to the new server on Monday."). That file is UTF-16 rather than UTF-8, so a plain-text search misses it; I only found it after decoding. I left it in place because you asked me not to change docs. It needs removing or a decision before the docs go out.
5. **minutes.md:** Totals for the 15 topic folders sum to 10,991 minutes. Reports is highest at 1,268 and mail lowest at 380. `data` and `meetings` have no checklist and are left out as not topic folders.
6. **hello.txt:** Five friendly lines describing the folder's contents.

The generator script is `/tmp/inp/xqx5s/work/build.py`; `check.txt` is my scratch cross-check.