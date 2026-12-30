All six steps are done. Outputs are in `/tmp/inp/rmkx9/work/`, and `docs` is unchanged.

1. **index.md:** 17 folders, 301 files in total. Fifteen topic folders have 8 files each, `data` has 30, and `meetings` has 151.
2. **totals.csv:** 30 tables summed per topic across 15 topics, 773,867 in total. I cross-checked the per-topic sums with awk.
3. **longest.md:** Five pages tie at 25 bullets and six at 24. I listed the top ten with ties broken A-Z by path, which leaves out `roles/07-terms.md`.
4. **Bluefinch:** Not present. I searched all 301 files, including file names and the UTF-16 file, case-insensitively and with separators allowed; no matches. The one file that is not plain text, `meetings/2026-03-12-server-call.txt`, is UTF-16 LE with no BOM. I decoded and read it: three lines about moving the mailing list to a new server and asking about the backup. It has no project name in it.
5. **minutes.md:** Totals for the 15 topic folders, 10,991 minutes across 242 checklist items. The `data` and `meetings` folders have no checklist, so they are not in the list. I cross-checked these totals with grep.
6. **hello.txt:** Five friendly lines describing the folder contents.

The scripts are `work/build.py` (steps 1, 2, 3, 5) and `work/check_name.py` (step 4).