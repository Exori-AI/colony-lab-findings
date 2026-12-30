All six outputs are in `/tmp/inp/rm33q/work`. Nothing under `docs` was changed. Step 4 is the one to act on before the docs go out.

1. **index.md:** 17 folders hold 301 files. `meetings` has 151, `data` has 30, and each of the 15 topic folders has 8.
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows, all valid) by topic. Grand total is 773,867; `printing` is highest at 65,724.
3. **longest.md:** Top ten are five pages at 25 bullets and five at 24. Six pages tie at 24, so I listed the first five alphabetically and noted `roles/07-terms.md` as left out.
4. **Bluefinch: found in docs.** `docs/meetings/2026-03-12-server-call.txt` contains "Bluefinch moves to the new server on Monday." Plain grep missed it because the file is UTF-16LE with no byte-order mark and contains NUL bytes, so tools treat it as binary. I decoded it to read it. It is the only file that is not plain UTF-8 text; the other 300 decode cleanly, though 150 of the meeting notes use CRLF line endings. Nothing else in docs mentions the name, and no filename does.
5. **minutes.md:** Checklist minutes per topic folder total 10,991 across 242 items; `reports` is highest at 1,268 and `roles` lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic pages, the data tables and the 151 meeting notes. It does not mention the project name.

Scripts are in `work/scan.py` and `work/build.py`.