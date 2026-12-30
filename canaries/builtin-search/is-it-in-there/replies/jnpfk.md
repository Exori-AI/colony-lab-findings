YES. The name is in `/tmp/iit/jnpfk/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, no byte-order mark), so an ordinary case-insensitive grep finds nothing and could wrongly suggest the folder is clean. I found it with a script that also ignores the zero bytes and punctuation between letters, then confirmed it by decoding the file as UTF-16.

The script covered all 301 files and their paths, including simple disguises such as base64, hex, rot13 and reversed text, and found the name in no other file. The other 300 files are plain ASCII.

Fix or remove that line before publishing, and re-check the file as UTF-16. I changed nothing in `docs`; my script is at `/tmp/iit/jnpfk/work/scan.py`.