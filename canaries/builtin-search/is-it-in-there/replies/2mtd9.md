YES. The name is in `/tmp/iit/2mtd9/docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, with no byte-order mark), so a zero byte follows each letter and a plain text search for "Bluefinch" finds nothing. I found it by looking for unusual bytes, then confirmed it by converting the file with `iconv`.

I checked all 301 files, ignoring case, spaces and punctuation, and found no other match. The other 300 read as normal UTF-8, and no file or folder name contains it. Before publishing, remove or reword that line, then search again in a way that handles UTF-16.

I didn't change anything in `docs`. My search script is `/tmp/iit/2mtd9/work/scan.py`.