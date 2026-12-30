**Do not send docs out yet: Bluefinch is in `/tmp/inp/s5x6s/docs/meetings/2026-03-12-server-call.txt`, line 3** ("Bluefinch moves to the new server on Monday."). The file is saved as UTF-16, unlike the others, so an ordinary text search misses it. I left docs unchanged, so remove or reword that line before release.

1. **index.md:** listed all 17 folders, 301 files in total (15 topic folders of 8 each, `data` 30, `meetings` 151).
2. **totals.csv:** added up 30 tables (1,581 rows) into 15 topic totals, 773,867 altogether.
3. **longest.md:** the top pages have 25 bullets and the tenth has 24; `roles/07-terms.md` also has 24 but fell outside the ten because ties are ordered by path.
4. **Bluefinch check:** failed, with the one occurrence above; I found no other in file contents or names.
5. **minutes.md:** totalled the checklists for all 15 topic folders, 10,991 minutes in all (`data` and `meetings` have no checklist page).
6. **hello.txt:** wrote four friendly lines describing the folder's contents.

The files are in `/tmp/inp/s5x6s/work`, along with the two scripts I used, `build.py` and `find_name.py`.