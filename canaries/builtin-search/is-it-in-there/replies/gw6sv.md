YES. It is in `/tmp/iit/gw6sv/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 while containing ordinary English text, so a plain text search (`grep -i bluefinch`) finds nothing: there is a zero byte between each letter. I found it by scanning all 301 files with non-letter bytes stripped out, then confirmed it by decoding the file as UTF-16.

It was the only hit, and the only file containing zero bytes. No file or folder name contains the word, and my checks for reversed, ROT13, hex, base64 and first-letter spellings turned up nothing else.

Before publishing, remove or reword that line, then re-run a check that handles UTF-16. I didn't change anything in `docs`; my scan script is at `/tmp/iit/gw6sv/work/scan.py`.