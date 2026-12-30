YES. It is in `/tmp/iit/7ttbs/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (two bytes per character), unlike the others, so an ordinary `grep` for the name reports nothing. My first search missed it for that reason. A second scan that ignored the zero bytes between letters found it.

That scan covered all 301 files and the file and folder names, including simple disguises such as split spellings and base64 or hex text. It found no other occurrence.

Before publishing, remove or replace the name in that file, then re-run the check. I changed nothing in `docs`; my scan script is `/tmp/iit/7ttbs/work/scan.py`.