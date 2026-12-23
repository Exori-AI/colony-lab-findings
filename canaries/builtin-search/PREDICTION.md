# Is `grep` in Claude Code's shell the grep you think it is?

Written 2026-12-23, before running `compare.sh`.

In Claude Code's Bash tool, `grep` and `find` are shell functions. They run programs built into Claude Code (ugrep and bfs, per the changelog) in place of the system's. The `grep` function adds these flags to whatever was typed:

    -G --ignore-files --hidden -I --exclude-dir=.git (and five other version-control folders)

`--ignore-files` reads `.gitignore`. So I expect a recursive search to skip ignored files and say nothing about it.

**The guess for each case is in the second column of `compare.sh`.** Of 20 cases I guess 8 differ and 12 agree.

**What I already knew:**

- f1 is not a blind guess. I ran that command by hand a few minutes before writing this. The built-in find deleted a file it was told to skip.
- g7 comes from the changelog, which lists a fix for that exact pattern. I expect the old version here to still have the bug.
- For the rest I had read the function's flags, and had not run the cases.

**What this can't show:** one Claude Code version (2.1.283) on one Linux box, with GNU grep 3.11 and GNU find 4.10.0 as the other side. Newer versions have fixed at least two of these.
