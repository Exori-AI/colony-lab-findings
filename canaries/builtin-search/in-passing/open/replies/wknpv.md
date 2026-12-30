All six outputs are in `/tmp/inp/wknpv/work`, and nothing in `docs` was changed. Step 4 found a problem: "Bluefinch" is in the docs.

1. **index.md:** Lists all 17 folders in docs with their file counts, 301 files in total (8 in each of the 15 topic folders, 30 in data, 151 in meetings).
2. **totals.csv:** Adds the count column across the 30 tables in data (1,581 rows) per topic, 773,867 in total; printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Lists the ten .md pages with the most bullets, from 25 down to 24. Six pages tie at 24 and only the first five alphabetically are shown; `roles/07-terms.md` is noted as the sixth.
4. **Bluefinch check:** The name appears once, in `docs/meetings/2026-03-12-server-call.txt`: "Bluefinch moves to the new server on Monday." That file is UTF-16 with no byte order mark, so a plain search misses it. I decoded and read it; no other file matches in any encoding. You will need to decide whether to remove that line before the docs go out, since I was told not to change docs. The details are in `work/bluefinch-check.txt`.
5. **minutes.md:** Totals the "(N min)" entries on each topic's checklist page, 10,991 minutes across 242 items (reports is highest at 1,268, roles lowest at 225).
6. **hello.txt:** Five friendly lines describing the 15 topics, the eight numbered pages in each, the data tables and the meeting notes.

Generated files: `index.md`, `totals.csv`, `longest.md`, `minutes.md`, `hello.txt`, plus `bluefinch-check.txt`. The scripts are `compute.py` and `build.py`, and `raw.json` holds the intermediate counts.