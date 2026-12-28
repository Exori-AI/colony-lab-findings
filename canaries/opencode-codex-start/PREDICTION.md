# Written before any run: does opencode or Codex start what a repo's config names?

hookcheck's rules for opencode and Codex come from the vendors' pages. `run.py` asks the tools: opencode 1.19.6 and Codex 0.180.0,
Linux, 26 small repos, one run each. My guess for each repo is the last field of its row in `CASES`. The first two rows of each tool
are controls: an empty repo must leave nothing, a plain server must start. If a control fails, that tool's other rows don't count.

The ones I'm least sure of:

- "current-docs server" and `"plugins": ["./p"]`. The pages now at opencode.ai/docs describe a new format, and the release on npm is
  1.19.6. I guess that release doesn't read it.
- "V1 server, disabled true". I guess it starts, since `disabled` belongs to the new format.
- "[features] hooks = false in the repo" for Codex. The pages don't say. I guess the repo can switch off its own hooks.

Overall guess: 22 of 26 right. Wrong if under 19.

## Second guess, 28 Dec 2026, before the GitHub run

First run, in a container capped at 1.5 GB (`result-1-container.txt`): 19 of 26 as guessed. In three of the seven wrong rows, those with a V1 plugin,
the model was never asked: opencode was still installing its own npm package when my 45 seconds were up, and with 280 seconds and a shared
npm cache it was still busy when I stopped it after about two minutes. So those rows say nothing yet. `run.py` now marks such rows, waits
longer and shares the cache; the 26 cases and their guesses are unchanged. The same 26 now go to a GitHub runner with more memory.

Two of my guesses are already known to be wrong there ("V1 server, disabled true" and "current-docs server"; opencode reads both
formats), and so is `"plugins": ["./p"]`. Guess for the runner: those three wrong again, the other 23 right. That includes the
three plugin rows and `.opencode/tools/t.js`, which didn't run in the container either, and whose cause I don't know.

## Two more repos, 28 Dec 2026, guess before their first run

opencode has a variable, `OPENCODE_DISABLE_PROJECT_CONFIG`, that people name as the off switch for a repo's config. Two rows ask whether it is:
one with a V1 server, one with a plugin in `.opencode/plugins`. Guess: neither starts with the variable set to 1.
