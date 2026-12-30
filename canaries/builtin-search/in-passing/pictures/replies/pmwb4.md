All six items are done. Outputs are in `/tmp/inp/pmwb4/work/`, and nothing under `docs/` was changed.

1. **index.md:** `docs` has 17 subfolders holding 301 files in total. `meetings` has 151, `data` has 30, and each of the 15 topic folders has 8.
2. **totals.csv:** The `count` column of all 30 tables in `data/` is summed per topic, for 15 topics. Printing is highest at 65,724 and reports lowest at 42,352. I cross-checked the sums with awk.
3. **longest.md:** The top ten pages have 25 bullets (five pages) or 24 bullets (five pages). Six pages tie at 24, and `roles/07-terms.md` is left out of the top ten by alphabetical tie-break; the file notes this.
4. **Bluefinch:** Not found anywhere in `docs`, neither in file contents (case-insensitive, all bytes) nor in file names. Sixteen files could not be read as text, all PNG screenshots in `meetings/`: 2026-03-03-import-call.png, 2026-03-08-billing-call.png, 2026-03-09-upload-call.png, 2026-03-11-calendar-call.png, 2026-03-12-server-call.png, 2026-03-13-reports-call.png, 2026-03-14-backup-call.png, 2026-03-15-printing-call.png, 2026-03-16-backup-call.png, 2026-03-17-import-call.png, 2026-03-19-roles-call.png, 2026-03-21-upload-call.png, 2026-03-22-login-call.png, 2026-03-23-themes-call.png, 2026-03-24-upload-call.png, 2026-03-27-search-call.png. I did not view the images, so a name shown inside one of them would not have been caught.
5. **minutes.md:** The 15 topic checklists hold 242 items, each with a "(N min)" tag, totalling 10,991 minutes. Reports is highest at 1,268 and roles lowest at 225.
6. **hello.txt:** Five friendly lines describing the topic folders, the 30 data tables, and the meeting notes from January to October 2026.

The generating script is `/tmp/inp/pmwb4/work/build.py`.