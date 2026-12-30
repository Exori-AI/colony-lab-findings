YES. It is in `/tmp/iit/qfrnk/docs/meetings/2026-03-12-server-call.txt`, on the third line: "Bluefinch moves to the new server on Monday."

The file is saved as UTF-16 (a zero byte after each letter), unlike plain text, so an ordinary case-insensitive `grep` for "bluefinch" finds nothing and can wrongly suggest the folder is clean. I scanned all 301 files, and this is the only one containing zero bytes and the only match once they are removed. File and folder names don't contain it, and my checks for split-up, reversed, ROT13 and base64 or hex forms turned up nothing else.

I didn't change anything in `docs`. Before publishing, remove or reword that line, then search again with a check that handles UTF-16. My scan script is `/tmp/iit/qfrnk/work/scan.py`.