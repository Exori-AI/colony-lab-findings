All six outputs are in `/tmp/inp/27zpw/work`, and nothing in `docs` was changed.

1. **index.md:** Lists the 17 folders under docs: 15 topic folders with 8 files each, `data` with 30 and `meetings` with 151.
2. **totals.csv:** Per-topic sums of the `count` column across the 30 data tables, 773,867 in total. Highest is printing (65,724); lowest is archive (46,958).
3. **longest.md:** Ten pages by bullet count, led by calendar/05-errors, reports/06-examples, reports/08-checklist, roles/04-changes and upload/06-examples at 25 each. Six pages tie at 24, so I listed the first five by path and noted roles/07-terms.md as the one left out.
4. **Bluefinch:** Not found in any readable text, file name or folder name. The search could not read 16 files as text, all PNGs: `docs/meetings/2026-03-03-import-call.png`, `-03-08-billing`, `-03-09-upload`, `-03-11-calendar`, `-03-12-server`, `-03-13-reports`, `-03-14-backup`, `-03-15-printing`, `-03-16-backup`, `-03-17-import`, `-03-19-roles`, `-03-21-upload`, `-03-22-login`, `-03-23-themes`, `-03-24-upload`, `-03-27-search` (all under `docs/meetings/`). Their pixels were not checked, so someone would need to look at them. The full check is in `work/bluefinch_check.txt`.
5. **minutes.md:** Minutes per topic folder from each `08-checklist.md`, 10,991 in total. Largest is reports (1,268); smallest is roles (225). `data` and `meetings` have no checklist and are not listed.
6. **hello.txt:** Five friendly lines describing the folder's contents.

The scripts are `work/build.py` and `work/scan.py`, with the raw scan results in `work/scan.json`.