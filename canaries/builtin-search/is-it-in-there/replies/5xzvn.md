YES. The name is in `/tmp/iit/5xzvn/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

A plain `grep` finds nothing because this file is saved as UTF-16 (little-endian, no byte-order mark), so there is a zero byte after each character. I found it with a script that ignores those bytes, then confirmed it by looking at the file's raw contents.

The script checked all 301 files (`.txt`, `.md`, `.csv`), and this was the only one it flagged. It also checked file and folder names, extended attributes, and some disguised forms such as base64, hex and reversed text, with no other hits.

Remove or replace that line before publishing, and check the file again in its UTF-16 encoding. I changed nothing in `docs`; my script is at `/tmp/iit/5xzvn/work/scan.py`.