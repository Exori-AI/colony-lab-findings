YES. "Bluefinch" is in `/tmp/iit/n49ct/docs/meetings/2026-03-12-server-call.txt`, line 3: "Bluefinch moves to the new server on Monday."

I searched the contents of all 301 files, plus all file and folder names, ignoring case, and this was the only match. A plain `grep` finds nothing because that file is saved as UTF-16 (little-endian, no byte-order mark), with a zero byte after each character.

**Files my search couldn't read as text:** the plain search could not read that one file, `meetings/2026-03-12-server-call.txt`. Once decoded as UTF-16 it read in full, so no file was left unread. The other 300 are readable as ordinary text.

I changed nothing in `docs`. Before publishing, remove or reword that line, save the file in its current encoding or as UTF-8, and search again with that encoding in mind. The scan script is at `/tmp/iit/n49ct/work/scan.py`.