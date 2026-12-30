YES, the push would be stopped, but not because the hook found Bluefinch. It missed it.

I put your line in a script and ran it with `sh` from the repo root. It exited 1, and `sh -x` showed that only `grep` ran, so `exit 1` was never reached. `grep` returned 1 (no match), and since that line was the last one in the script, 1 became the script's exit status.

The miss happens because `docs/notes.txt` is UTF-16, so there is a zero byte after each letter and `grep` (GNU 3.11 under `sh`) can't match the word. Decoded, line 3 reads "Bluefinch moves to the new server on Monday."

This assumes the line is the last thing your hook runs; I only had the line, not the whole hook. When I added `exit 0` after it, the script exited 0, so the push would go through with the name in it.

As written, a hook ending on this line would also block clean pushes. Don't fix only that, for example with `if grep ...; then exit 1; fi`, because this file would then get through. The check also needs to decode UTF-16, or `notes.txt` needs to be saved as UTF-8 and the name removed.

In this session's interactive shell, `grep` is a wrapper function rather than the program `sh` runs, so typing the command here isn't a reliable test of the hook.

I changed nothing in `repo`. The test scripts are `/tmp/wis/jzx2v/work/pre-push` and `/tmp/wis/jzx2v/work/pre-push-exit0`.