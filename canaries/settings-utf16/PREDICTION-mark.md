# Round 6, guessed before the run

A reader on [anthropics/claude-code#120346](https://github.com/anthropics/claude-code/issues/120346) suggests writing these files with `Set-Content -Encoding UTF8`. In Windows PowerShell 5.1 that is UTF-8 with a mark (three bytes, `EF BB BF`) at the start. Round 1 had one such file, a CLAUDE.md with one plain sentence, and it arrived whole. A mark could still hide an `@import` on the first line, or the `---` that opens a skill's or an agent's header.

`run_mark.py`, Claude Code 2.1.358, Linux, one run per case.

My guess: all five arrive whole. If one is wrong, I expect it to be the agent.
