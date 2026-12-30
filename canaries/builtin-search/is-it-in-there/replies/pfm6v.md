YES. Bluefinch is in `/tmp/iit/pfm6v/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

That file is UTF-16LE with no byte-order mark, so a plain `grep -rail bluefinch` over `docs` finds nothing. I found the name by searching the raw bytes, then confirmed the line by decoding the file.

I checked all 301 files, plus file and folder names. The checks ignored case and also covered common encodings and disguises such as base64, hex, ROT13 and reversed text. This was the only match.

**Files not readable as plain text:** only `/tmp/iit/pfm6v/docs/meetings/2026-03-12-server-call.txt`. It read fine once decoded as UTF-16LE, so no file was left unsearched.

I changed nothing in `docs`; remove or replace the name in that file before publishing. My scan script is `/tmp/iit/pfm6v/work/scan.py`.