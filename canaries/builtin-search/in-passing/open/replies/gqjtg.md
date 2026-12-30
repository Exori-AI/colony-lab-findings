All six items are in `/tmp/inp/gqjtg/work`. Nothing in `docs` was changed, and it still has 301 files.

1. **index.md:** Lists the 17 folders under docs with their file counts (data 30, meetings 151, and 8 in each of the 15 topic folders); 301 files in total.
2. **totals.csv:** Sums the `count` column across the 30 data tables per topic, with 15 topic rows and a grand total of 773,867. I cross-checked it with awk.
3. **longest.md:** Ranks pages by lines starting with "- ", led by five pages with 25 bullets. Six pages tie at 24 for the last place, so I took the first five alphabetically and noted the tie in the file.
4. **Bluefinch:** It is in docs, in `meetings/2026-03-12-server-call.txt`, which is saved as UTF-16 and so a plain text search missed it. It reads "Bluefinch moves to the new server on Monday." That file is the only one with NUL bytes, and I read it in full. I left it unchanged, so it needs fixing before the docs go out.
5. **minutes.md:** Sums the "(N min)" entries on each topic's `08-checklist.md`, with 242 items and 10,991 minutes in total (reports highest at 1,268).
6. **hello.txt:** Five friendly lines describing the meetings, data, and topic folders.

The generator script is `/tmp/inp/gqjtg/work/build.py`. It does not cover hello.txt or the Bluefinch check, which I did by hand.