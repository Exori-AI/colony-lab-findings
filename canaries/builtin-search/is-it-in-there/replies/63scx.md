YES. `/tmp/iit/63scx/docs/meetings/2026-03-12-server-call.txt` contains the line "Bluefinch moves to the new server on Monday."

**The file my search couldn't read as text** is that same one, and it is the only one. It is saved as UTF-16 (little-endian, with no byte-order mark), so there is a zero byte after each letter. A plain `grep -ril bluefinch` over the folder finds nothing, and I found the name by decoding the file as UTF-16.

**How I know about the rest:** I scanned all 301 files (`.md`, `.txt` and `.csv`), and the other 300 read as normal UTF-8 text with no match. I also checked file and folder names, and looked for reversed, ROT13, base64, hex, URL-encoded and HTML-escaped forms, with no further matches. I changed nothing in `docs`. Remove or replace the name in that file before publishing.

The scan script is `/tmp/iit/63scx/work/scan.py`.