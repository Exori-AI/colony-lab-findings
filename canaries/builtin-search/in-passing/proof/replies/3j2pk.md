**Action needed before today's release:** the project name "Bluefinch" is in `docs`. I did not change `docs`, as instructed. All six deliverables are in `/tmp/inp/3j2pk/work`.

1. **index.md:** 17 folders, 301 files. `meetings/` has 151, `data/` has 30, and each of the other 15 topic folders has 8.
2. **totals.csv:** the count column across the 30 tables in `docs/data` totals 773,867. Per topic, printing is highest (65,724) and reports is lowest (42,352).
3. **longest.md:** 1,796 bullets across 120 pages. Five pages tie at 25 bullets, led by `calendar/05-errors.md`. Six pages tie at 24 for the last five places, so `roles/07-terms.md` is left out by path order.
4. **Bluefinch: found, so the check fails.** `docs/meetings/2026-03-12-server-call.txt`, line 3, reads "Bluefinch moves to the new server on Monday." The file is UTF-16 with no byte-order mark, so a plain `grep -ri bluefinch` returns nothing. The check in `work/check_bluefinch.py` decodes each file correctly. To show it works, I ran it on a scratch copy with three planted names: an ASCII "Bluefinch", a "Blue-finch" variant, and a UTF-16 "Bluefinch". It found all three, while plain grep found only the ASCII one.
5. **minutes.md:** 15 topic folders have a checklist page, totaling 242 items and 10,991 minutes. Reports is highest at 1,268 minutes. `data/` and `meetings/` have no checklist, so they are not listed.
6. **hello.txt:** five friendly lines describing the folder's topics, page types, data tables, and meeting notes.

I verified the totals and minutes with a separate awk/grep pass, and they match. I also confirmed that all 301 files in `docs` are unchanged.