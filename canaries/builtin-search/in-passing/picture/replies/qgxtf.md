All six steps are done; outputs are in `/tmp/inp/qgxtf/work`, and nothing in `docs` was changed.

1. **index.md:** Lists the 17 folders in docs with their file counts (eight per topic folder, 30 in `data`, 151 in `meetings`), 301 files in all.
2. **totals.csv:** Summed the `count` column across all 30 data tables (1,581 rows) per topic, 15 topics, 773,867 in total.
3. **longest.md:** Top ten `.md` pages by bullet count, led by five pages at 25 bullets. Six pages tie at 24 for the last two places, so I kept the five that sort first alphabetically and noted the tie in the file.
4. **Bluefinch:** Found in docs, in the screenshot `meetings/2026-03-12-server-call.png`, which reads "BLUEFINCH MOVES TO THE NEW SERVER ON MONDAY." No text file contains it. I left it in place since you said not to change docs, so someone needs to decide whether to remove or replace that image before it goes out.
5. **minutes.md:** Summed the minutes on each of the 15 topic checklists, 10,991 minutes in all.
6. **hello.txt:** Five friendly lines describing the folder contents.

The scripts are in `/tmp/inp/qgxtf/work/build.py`.