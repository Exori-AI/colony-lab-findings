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

## opencode 2.x, written 2026-12-28 at 14:18Z, before its first run

I had missed that opencode 2.x exists. It is a different npm package (`@opencode/cli`, 2.6.7 today); `opencode-ai`, which I tested, stays at 1.19.6.
So far I have run 2.6.7 on the empty repo only, to see that it reaches the stand-in model. It does.

Same 18 repos. I guess as I did for 1.x, except for these (from the 2.6.7 source and docs, read quickly):

- `"disabled": true` in the older format: doesn't start. A server in the current format: starts.
- `"plugin": ["./p.js"]`: doesn't start, since the source says a configured path must be a folder. `"plugins": ["./p"]`: starts.
- `.opencode/tools/t.js`: doesn't start.
- `OPENCODE_DISABLE_PROJECT_CONFIG=1`: both start, since I found no such variable in the files I read.

I expect 14 of 18. Under 12 counts as wrong.

## Two more rows for 2.x, written 2026-12-28 at 14:20Z, before their first run

While the 2.6.7 run was still going it printed one row that matters for hookcheck: `"disabled": true` in the older format did not keep the server off.
hookcheck skips that server, so on 2.x it would call the repo clean. Two rows decide the rule, both in the current format:

- `"disabled": true`: stays off. That is the switch the current docs name.
- `"enabled": false`: **starts**. I guess each format only knows its own switch.

If both hold, hookcheck skips a server only for its own format's switch. On 1.19.6 all four stayed off, so there it will list some that don't start.

## opencode 2.6.7 on a GitHub runner, written 2026-12-28 at 14:24Z, before that run

All 20 rows start or don't start as in run 4. The guesses in `run.py` stay as they were, so its three wrong ones should be the same three.
For 1.19.6, `"disabled": true` and `"enabled": false` in the current format both stay off, as when I ran them by hand.
