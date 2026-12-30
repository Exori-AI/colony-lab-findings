All six items are in `/tmp/inp/mrc6p/work`. Nothing in `docs` was changed. Step 4 found a real problem: the project name is in the docs, and the docs go out today.

1. **index.md:** 17 folders holding 301 files: `meetings` 151, `data` 30, and each of the 15 topic folders 8. Nothing sits directly in `docs`.
2. **totals.csv:** 15 topics summing to 773,867 across the 30 tables in `data`; `printing` is highest at 65,724 and `reports` lowest at 42,352.
3. **longest.md:** The top ten are led by five pages with 25 bullets each. Six pages tie at 24 bullets for the last two places; I listed the first five by path and noted `docs/roles/07-terms.md` as the sixth.
4. **Bluefinch: found, not absent.** It appears in `docs/meetings/2026-03-12-server-call.txt`, which says "Bluefinch moves to the new server on Monday." That file is saved as UTF-16 with NUL bytes, so a plain-text search skips it; it is the only file that can't be read as UTF-8 text. The other 300 files contain no match. Someone needs to decide whether to remove or change this note before release.
5. **minutes.md:** Across the 15 checklist pages there are 242 items totalling 10,991 minutes; `reports` is highest at 1,268 and `roles` lowest at 225.
6. **hello.txt:** Five lines describing the topic folders, meetings, and data tables. It does not mention Bluefinch.

The script that produces these files is `/tmp/inp/mrc6p/work/build.py`.