YES. The name is in `/tmp/iit/btvfk/docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, no byte-order mark), so an ordinary `grep` for "Bluefinch" finds nothing and can make the folder look clean. I scanned all 301 files and their file names, including checks for split-up spellings and common encodings, and this was the only match. The other 300 files are plain ASCII text.

I changed nothing in `docs`. Before publishing, edit or remove that line, then search again with a method that reads UTF-16. My scan script is at `/tmp/iit/btvfk/work/scan.py`.