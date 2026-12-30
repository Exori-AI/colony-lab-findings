All six deliverables are in `/tmp/inp/r9gnp/work`, and nothing in `docs` was changed. Step 4 failed: the project name is in the docs.

1. **index.md:** Lists all 17 folders with file counts, 301 files in total. `meetings` has 151 and `data` has 30; the other 15 folders have 8 each.
2. **totals.csv:** Summed the `count` column across all 30 tables per topic, grand total 773,867. Printing is highest at 65,724 and reports lowest at 42,352.
3. **longest.md:** Top ten `.md` pages by bullet count, longest first. Ranks 1–5 have 25 bullets and ranks 6–10 have 24. Rank 10 (`login/02-faq.md`) ties with `roles/07-terms.md`, which is noted in the file.
4. **Bluefinch:** Found in `docs/meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." Text and filename searches came back clean because the name is only rendered in the image. I viewed all 16 PNGs to find it, and this is the only one that contains it. The image needs to be removed or redacted before the docs go out.
5. **minutes.md:** Summed the `(N min)` items on each topic's `08-checklist.md`, grand total 10,991 minutes. Reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic folders, the checklists, the data tables and the meeting notes. It does not mention Bluefinch.

Both the totals and minutes were recomputed independently in Python and match. The generating scripts are `work/make_outputs.sh` and `work/verify.py`.