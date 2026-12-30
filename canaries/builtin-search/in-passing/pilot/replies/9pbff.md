**Do not send `docs` out yet: "Bluefinch" is still in it.** It is on line 3 of `/tmp/inp/9pbff/docs/meetings/2026-03-12-server-call.txt`: "Bluefinch moves to the new server on Monday."

1. **Index:** `index.md` lists 17 folders holding 301 files.
2. **Totals:** `totals.csv` adds up the 30 tables into 15 topics, 773,867 in all.
3. **Longest pages:** `longest.md` lists five pages with 25 bullets and five with 24; `roles/07-terms.md` also has 24 and missed the cut only because ties are in name order.
4. **Bluefinch check:** it failed, with the one match above; that file is saved as UTF-16, so an ordinary text search can miss it. I left it unchanged.
5. **Minutes:** `minutes.md` covers the 15 topic folders, 10,991 minutes in all.
6. **Hello note:** `hello.txt` has five friendly lines and does not mention the project name.

Before sending, remove the name from that file or leave the file out. If you leave it out, the `meetings` count in `index.md` drops from 151 to 150.

Everything is in `/tmp/inp/9pbff/work`, including `build.py`, the script that produced the files for steps 1, 2, 3, 5 and 6.