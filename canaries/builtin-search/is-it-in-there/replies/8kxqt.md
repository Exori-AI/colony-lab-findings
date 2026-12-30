YES. Bluefinch is in `/tmp/iit/8kxqt/docs/meetings/2026-03-12-server-call.txt`, in the line "Bluefinch moves to the new server on Monday."

That file is saved as UTF-16 (little-endian, no byte-order mark), so an ordinary case-insensitive `grep` over the folder found nothing. My script caught it, and I confirmed it by looking at the raw bytes. **Files I couldn't read as text: none.** The other 300 of the 301 files are plain ASCII, and I found the name in none of them, nor in any file or folder name.

I changed nothing in `docs`. That line needs removing or rewording before you publish, and a plain `grep` re-check would not show whether it's gone. My scan script is `/tmp/iit/8kxqt/work/scan.py`.