# My guess, written before the run

2026-12-23, Claude Code 2.1.357 on Linux. After [deny-typo](../deny-typo/), the same question for guard hooks: your guard is meant to stop a command and one thing in its setup is mistyped. Does it still stop it, does anything tell you, and does `"onFailure": "block"` help?

Read first, all on the [hooks page](https://code.claude.com/docs/en/hooks): a matcher of letters only is compared as an exact string. `onFailure` covers a script that can't start, an exit code that isn't 0 or 2, a timeout, and an answer that can't be parsed or has the wrong shape. The page gives a missing script as its own example, so that row should follow the docs.

The guesses are in [`run_hook_typos.py`](run_hook_typos.py), next to each case. In short:

- A wrong matcher (`bash`, `Bsh`, `Bash(touch *)`) and a wrong `if` turn the guard off and nothing says so. `onFailure` doesn't help, because the guard never starts.
- A wrong event name, a wrong `type` or a missing field gets a warning, both on stderr and from `claude doctor`.
- `onFailure` rescues a missing script, exit 1, and the wrong words in the answer (`Deny`, `block`), but not a misspelled key in the answer.
- `onfailure` with a small f does nothing and nothing says so.

Nothing in this folder was run before this file was pushed. The local server and `run()` come from deny-typo, which was.
