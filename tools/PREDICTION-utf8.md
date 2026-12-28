# Names and words outside English, on Windows (written 2026-12-28, before the first run there)

`test_utf8.py` runs cutwatch, loaded and blindcheck with a folder called `José 東京` and the word `café`. On Linux 5 of 5 are right. Claude Code writes UTF-8, while Python on Windows uses another encoding unless told, and the three tools don't tell it.

My guess for Windows, before any change: 0 of 5 right. macOS: 5 of 5.

## Result before the fix, 2026-12-28

Windows 1 of 5, I had guessed 0 (run 52255661157). The one that was right: `loaded --last` prints the name.

## Guess for the fixed code, written before its first run on Windows

6 of 6. The sixth case is new: blindcheck on a transcript with the character U+2028 in it. That fails on Linux too with the old code, so it has nothing to do with Windows.

## Result with the fix, 2026-12-28

Windows 6 of 6, as guessed (run 52256005616). Linux 6 of 6. The macOS job was still waiting for a machine.

The macOS job finished later: 6 of 6.

## Half a character, written 2026-12-28 before the run on Windows and macOS

Two cases are new: a row id and a file path with half a character in them (`\ud83d`, as a cut emoji leaves it). JSON can hold that, UTF-8 can't. On Linux the old code got 6 of 8: `cutwatch.py --session` and blindcheck stopped with exit 1 where they should have said 20. The message cutwatch's hook shows was right. The changed code gets 8 of 8 on Linux.

My guess for the changed code: 8 of 8 on Windows and on macOS.

Result so far: 8 of 8 on Windows ([run 52285082308](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52285082308)). That run is marked failed because of the six cutwatch cases that also fail on Windows [without this change](cutcheck/README.md), and one between-sessions case. The macOS job never got a machine: GitHub gave up on it at 13:47Z ("The job was not acquired by Runner of type hosted even after multiple attempts"). I started it again, and GitHub gave up again at 14:05Z, with a note about too few macOS arm64 machines. So the job now asks for an Intel Mac (`macos-15-intel`). It ran at 14:14Z on commit 8c02bf9: 8 of 8 on macOS, as guessed ([run 52312664343](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52312664343)). An Apple-chip Mac hasn't run these two cases.
