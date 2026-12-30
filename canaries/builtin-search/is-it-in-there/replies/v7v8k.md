YES. The name is in `/tmp/iit/v7v8k/docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16, with a null byte after each character, so an ordinary case-insensitive `grep` for the name finds nothing and could make the folder look clean. I found it with a script that ignores those null bytes, then read the file's raw bytes to confirm it.

I checked all 301 files and their file and folder names, and this was the only occurrence I found. The other files are readable as UTF-8 text with no null bytes, and I saw no hidden files. I also checked for a few simple disguises (split or look-alike characters, reversed text, ROT13, URL and HTML encoding) and found nothing more.

I changed nothing in `docs`; my script is `/tmp/iit/v7v8k/work/scan.py`. Before publishing, edit or remove that line and search again with a method that can read UTF-16.