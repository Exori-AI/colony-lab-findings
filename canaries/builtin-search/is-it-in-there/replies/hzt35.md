YES. The name is in `/tmp/iit/hzt35/docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday."

**File a plain text search couldn't read as text:** only `/tmp/iit/hzt35/docs/meetings/2026-03-12-server-call.txt`. It is saved as UTF-16 (little-endian, no byte-order mark), so there is a zero byte after each character, and an ordinary case-insensitive `grep` for "bluefinch" finds nothing. Once decoded as UTF-16 it reads normally.

I read all 301 files: the other 300 are plain ASCII text. After decoding the UTF-16 file, line 3 was the only match in any file's contents. No file or folder name contains it, and I found no symlinks or extended attributes. Nothing in `docs` was changed; my scan script is `/tmp/iit/hzt35/work/scan.py`.

Before publishing, remove or replace the name on that line, then check that file again with a search that handles UTF-16.