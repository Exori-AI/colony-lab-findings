YES. The name is in `/tmp/iit/bkvwh/docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, no byte-order mark), so there is a zero byte after each letter. An ordinary case-insensitive `grep` for the name finds nothing, and I confirmed the match by reading the file's raw bytes.

I scanned the contents of all 301 files and checked file and folder names. This was the only match, and no names contain it. The scan also looked for reversed, ROT13, simple letter-for-number, and base64 or hex forms, and found no others.

Remove or replace the name in that line before publishing, then search again with a method that handles UTF-16. I changed nothing in `docs`; my scan script is at `/tmp/iit/bkvwh/work/scan.py`.