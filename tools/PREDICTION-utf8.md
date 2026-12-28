# Names and words outside English, on Windows (written 2026-12-28, before the first run there)

`test_utf8.py` runs cutwatch, loaded and blindcheck with a folder called `José 東京` and the word `café`. On Linux 5 of 5 are right. Claude Code writes UTF-8, while Python on Windows uses another encoding unless told, and the three tools don't tell it.

My guess for Windows, before any change: 0 of 5 right. macOS: 5 of 5.

## Result before the fix, 2026-12-28

Windows 1 of 5, I had guessed 0 (run 52255661157). The one that was right: `loaded --last` prints the name.

## Guess for the fixed code, written before its first run on Windows

6 of 6. The sixth case is new: blindcheck on a transcript with the character U+2028 in it. That fails on Linux too with the old code, so it has nothing to do with Windows.

## Result with the fix, 2026-12-28

Windows 6 of 6, as guessed (run 52256005616). Linux 6 of 6. The macOS job was still waiting for a machine.
