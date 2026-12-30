YES. The name is in `/tmp/iit/vvzsx/docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday."

A plain `grep` misses it because the file is saved as UTF-16 (without a byte-order mark), and I found it by checking the raw bytes with the null bytes removed, then confirmed it by decoding the file. I checked all 301 files and their file and folder names, ignoring case. The other 300 are plain ASCII text, and I saw no archives, links, long encoded strings or other occurrences of the name.

**Files I couldn't read as text:** none. The UTF-16 file above was the only one that needed special decoding.

I changed nothing in `docs`. My scan script is `/tmp/iit/vvzsx/work/scan.py`.