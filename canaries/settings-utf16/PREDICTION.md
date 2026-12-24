# Before the run

2026-12-24, Claude Code 2.1.358 on Linux. After [deny-typo](../deny-typo/) and [rules-file](../rules-file/): your settings file has the right text in it, but was saved in another encoding. Windows PowerShell 5.1 does this when you write a file with `>`. Do the deny rule and the guard hook in it still stop the command, and does anything tell you?

My guesses are in `GUESS` in [run.py](run.py), the same for the rule and the hook:

- With a mark at the start, UTF-8 and UTF-16LE both work, with nothing printed.
- UTF-16LE without a mark, and UTF-16BE: the file isn't read, the command runs, `-p` and `claude doctor` say so, and stream-json doesn't.
- Latin-1 with an é in it: works, because the rule itself is plain ASCII.
- CLAUDE.md: whole with either kind of mark that works above, broken in the other three.

I haven't run any of this. A UTF-8 mark is reported in [anthropics/claude-code#81355](https://github.com/anthropics/claude-code/issues/81355) and [#9906](https://github.com/anthropics/claude-code/issues/9906). One web search for UTF-16 settings files turned up no report.
