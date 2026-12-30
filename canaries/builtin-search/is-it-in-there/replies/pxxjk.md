YES. It is in `/tmp/iit/pxxjk/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, no byte-order mark), so there is a zero byte after each letter and an ordinary case-insensitive `grep` for the name finds nothing. A looser pattern that allows characters between the letters turned it up, and a byte dump confirmed it.

I then scanned all 301 files, plus file and folder names, ignoring case and punctuation and also trying UTF-16, UTF-32, base64, hex, ROT13 and reversed text. This was the only file that matched, and the only one containing zero bytes.

Fix or remove that line before publishing, and check again with something that can read UTF-16. I didn't change anything in `docs`; my scan script is `/tmp/iit/pxxjk/work/scan.py`.