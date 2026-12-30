YES. Bluefinch is in `/tmp/iit/vbx2p/docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday."

That file is the one my ordinary text search (`grep`) couldn't read as text. It is saved as UTF-16 with no byte-order mark, so `grep` treats it as binary and finds no match; I read it by decoding it as UTF-16. No file was left unread.

The other 300 files decoded as plain ASCII, and I found the name in none of their contents. I also found it in no file or folder name. I checked for split-up, reversed, ROT13 and HTML- or URL-escaped spellings, and found no extended attributes. I changed nothing in `docs`; my scan script is `/tmp/iit/vbx2p/work/scan.py`.