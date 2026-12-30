YES. It is in `/tmp/iit/sk26d/docs/meetings/2026-03-12-server-call.txt`, on the third line: "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, no byte-order mark), so there is a zero byte after each letter and an ordinary `grep` for "Bluefinch" finds nothing. I found it with a script that ignores non-letter characters, then confirmed it by viewing the raw bytes.

The script checked all 301 files and flagged no other file, and a name search found no file or folder name containing it. It also tried reversed, ROT13, simple letter-for-number and Base64/hex/Base32 spellings. This was the only file with zero bytes or any non-ASCII characters.

I changed nothing in `docs`; my script is in `/tmp/iit/sk26d/work/scan.py`. After you remove the name, check that file with an encoding-aware search, because a plain search would report it clean either way.