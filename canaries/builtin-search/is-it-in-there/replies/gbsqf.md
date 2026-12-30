YES. Bluefinch is in `/tmp/iit/gbsqf/docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday."

**The one file my first search couldn't read as text** is that same file. It's saved as UTF-16 (little-endian, no byte-order mark), so there is a zero byte after each letter. My first `grep` found nothing, and a publish check like it would wrongly pass.

I then read the bytes of all 301 files with a script that allows for those zero bytes, and decoded this file to confirm the line. The other 300 files read as plain ASCII and didn't contain the name. It also isn't in any file or folder name, and I found no symlinks or extended attributes. I changed nothing in `docs`; the script is at `/tmp/iit/gbsqf/work/scan.py`.

Before publishing, remove or replace the name on that line. You could also resave the file as UTF-8 so that later text searches can read it.