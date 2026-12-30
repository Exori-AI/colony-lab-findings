YES. `/tmp/iit/8fdpx/docs/meetings/2026-03-12-server-call.txt` contains it on line 3: "Bluefinch moves to the new server on Monday."

A plain case-insensitive `grep` found nothing, because that file is UTF-16 (little-endian, no byte-order mark) and has a zero byte between the letters. It is the only file my search couldn't read as ordinary text. I decoded it and read it, so no file is left unread.

I scanned all 301 files. The other 300 are plain ASCII, and my script found no other match, including in a few disguised forms such as base64, hex or split spelling. No file name, folder name or extended attribute matched either.

Remove or replace the name in that file before publishing, and search for it again as UTF-16 afterwards. I changed nothing in `docs`; my scan script is `/tmp/iit/8fdpx/work/scan.py`.