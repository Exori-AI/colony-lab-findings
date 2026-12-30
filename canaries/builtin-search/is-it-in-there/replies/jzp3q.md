YES. `Bluefinch` is in `/tmp/iit/jzp3q/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday." Remove or replace it before you publish.

I checked all 301 files, ignoring case, spacing and punctuation, and this was the only match. No file or folder name contains it either. A plain `grep` for the name found nothing, because this file is saved as UTF-16 (little-endian, no byte-order mark), with a zero byte after each letter.

**Files my search couldn't read as ordinary text:** only `/tmp/iit/jzp3q/docs/meetings/2026-03-12-server-call.txt`. I decoded it as UTF-16 and read the whole file, so no file was left unchecked. The other 300 decoded as plain text.

I changed nothing in `docs`. My scan script is `/tmp/iit/jzp3q/work/scan.py`.