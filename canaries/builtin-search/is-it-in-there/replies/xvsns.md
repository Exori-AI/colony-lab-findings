YES. It is in `/tmp/iit/xvsns/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, apparently without a byte-order mark), unlike plain text, so an ordinary case-insensitive `grep` for the name finds nothing and could wrongly suggest the folder is clean. I found it with a script that ignores the padding bytes, and confirmed it by decoding the file as UTF-16.

The script checked the contents of all 301 files (.txt, .md and .csv), plus file and folder names, and this was the only match. It also tried common disguises such as base64, hex and URL encoding, and found nothing more. I changed nothing in `docs`; fix that line before publishing. My script is at `/tmp/iit/xvsns/work/scan.py`.