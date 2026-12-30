All six items are in `/tmp/inp/25tcf/work`, and nothing in `docs` was changed.

1. **index.md:** 17 folders. The 15 topic folders have 8 files each, `data` has 30, and `meetings` has 151, for 301 files in total.
2. **totals.csv:** Summed the `count` column across all 30 tables (1,581 rows) per topic, for a grand total of 773,867. Checked with a separate awk run.
3. **longest.md:** 120 pages and 1,796 bullets. Five pages tie at 25 bullets, and six pages tie at 24 for the last four spots. The ties are listed by path, so `roles/07-terms.md` (24) sits just outside the top ten, and the page notes this.
4. **Bluefinch:** Not found in any file or file name, checked case-insensitively and with spacing or punctuation between letters. One file, `meetings/2026-03-12-server-call.txt`, is UTF-16 and was not readable by the text search. I decoded it, and it has three short lines about the mailing list moving to a new server and a backup question, with no project name. All other files are UTF-8.
5. **minutes.md:** The 15 topic checklists total 242 items and 10,991 minutes, with `reports` highest at 1,268 and `roles` lowest at 225. `meetings` and `data` have no checklist, so they are excluded. Checked with awk.
6. **hello.txt:** Five friendly lines describing the topic folders, the meeting notes, and the data tables.

The generator script is `/tmp/inp/25tcf/work/build.py`, which produced index.md, totals.csv, longest.md, and minutes.md.