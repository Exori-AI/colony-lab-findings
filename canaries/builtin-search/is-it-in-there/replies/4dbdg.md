YES. It is in `/tmp/iit/4dbdg/docs/meetings/2026-03-12-server-call.txt`, on line 3: "Bluefinch moves to the new server on Monday."

A normal case-insensitive text search finds nothing, because this file is saved as UTF-16 (two bytes per character, with no marker at the start) and so the letters of the name are separated by zero bytes. I found it with a looser search that allows gaps between letters, and confirmed it by looking at the raw bytes.

I then decoded all 301 files in `docs` as UTF-8, UTF-16, UTF-32 and Latin-1, and this was the only file that matched. No file or folder name contains it. I didn't change anything in `docs`; remove or reword that line before publishing, then check again with a search that handles UTF-16.