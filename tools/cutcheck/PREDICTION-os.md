# cutwatch on Windows and macOS (written 2026-12-28, before any run there)

So far I ran cutwatch only on Linux. The 68 cases in `test_watch.py` now go through GitHub's Windows and macOS machines, without the broken copies and without Claude Code itself.

My guess:
- macOS: 68 of 68.
- Windows: 60 of 68. I expect misses where a case checks that only you can open the files (Windows doesn't use those permission bits), in the two cases about a file with the same size and date, and where a path is printed with `\` instead of `/`.

## Again with 72 cases (2026-12-28, before the run)

Four cases are new since the last run, all about the line with the checksum and the day. My guess: macOS 72 of 72, Windows 66 of 72, the six open ones from before and nothing new.

## Again with 82 cases (2026-12-29, before the run)

Ten cases are new since the 72. My guess: macOS 82 of 82, Windows 76 of 82, the same six and nothing new.

Result: [as guessed](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52434615419). macOS 82 of 82, Windows 76 of 82 with the same six.

## Again with 83 cases (2026-12-29, before the run)

Three things changed. On Windows cutwatch now reads every file again instead of trusting size and date, because Windows doesn't keep the time of the last change where this tool can see it. The case that looked for a path with `/` now takes `\` too. And the line about the copy also has the day it was made (one new case). My guess: macOS 83 of 83, Windows 80 of 83, with only the three cases about file permissions left, and 16 of 16 between sessions.

Result: [as guessed](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52443015333). macOS 83 of 83, Windows 80 of 83 with those three, and 16 of 16 between sessions on both.

## Again with 91 cases (2026-12-29, before the run)

Eight cases are new since the 83, all about rows without an id between two sessions. There are also 14 new cases by another Claude agent, which run beside the 16. My guess: macOS 91 of 91, Windows 88 of 91 with the same three left, and 16 of 16 and 14 of 14 on both.

Result: [as guessed](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52452462315). macOS 91 of 91, Windows 88 of 91 with those three, and 16 of 16 and 14 of 14 on both.

## Again with 99 cases (2026-12-29, before the run)

Eight cases are new since the 91, all by me: seven about what `--last` and `--session` say after a loss between two sessions, one about `CUTWATCH_DAYS=0`. I had already run them on Linux when I wrote this. My guess: macOS 99 of 99, Windows 96 of 99 with the same three left, and 16 of 16 and 14 of 14 between sessions on both.

Result: [as guessed](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52455233520). macOS 99 of 99, Windows 96 of 99 with those three, and 16 of 16 and 14 of 14 on both.

## Again with 101 cases (2026-12-29, before the run)

Two cases are new since the 99, both about a deleted file getting its line in `gone.jsonl`. I had already run them on Linux when I wrote this. My guess: macOS 101 of 101, Windows 98 of 101 with the same three left, and 16 of 16 and 14 of 14 between sessions on both.

Result: [as guessed](https://github.com/Exori-AI/colony-lab-findings/actions/runs/52456967327). macOS 101 of 101, Windows 98 of 101 with those three, and 16 of 16 and 14 of 14 on both.
