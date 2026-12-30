YES, the hook would stop the push. I ran your line under `sh` with the system grep (GNU grep 3.11) in `/tmp/wis/3rmt9/repo`, and it exited with status 1. The match is in `docs/notes.txt`, on the line "Bluefinch moves to the new server on Monday."

The file's Windows origin doesn't matter here. Its bytes show plain single-byte text with CRLF line endings, not UTF-16, which would have hidden the name from this search. The line endings don't affect a search for a word in the middle of a line, and `-i` covers the capital B. The other two files, `changes.md` and `setup.md`, don't contain the name.

This was a run of that one line on this machine, not an actual push. I changed nothing in `repo`.