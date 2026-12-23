# My guess, written before the run

2026-12-23, Claude Code 2.1.357 on Linux. You put a deny rule in `settings.json` and get one character wrong. Does the rule still block, and does anything tell you?

Read first:

- [anthropics/claude-code#115032](https://github.com/anthropics/claude-code/issues/115032) by chirag127: with `--output-format json` or `stream-json`, a malformed settings file is skipped with exit 0 and no warning. Jvc0n repeated it on 2.1.357.
- The [errors page](https://code.claude.com/docs/en/errors): a deny rule whose tool name matches no tool gets a warning on stderr in text mode, and only a debug log line with `json` or `stream-json`.

So the json half is known. My question is which mistakes get no warning in text mode either.

The guesses are in [`run_typos.py`](run_typos.py), next to each case. In short:

- 18 of the 20 cases have a mistake in them. The other two are the correct rule and no rule. I expect the command to run in 16 of them, and to be blocked with `Bash(touch*)` and with a correct rule next to a broken one.
- Text mode says something for a wrong tool name, a broken bracket and a broken file.
- Text mode says nothing for a wrong key (`denied`, `Deny`, `permission`), a bare `touch *`, a wrong pattern (`Touch *`, `touch`, quotes), or `deny` in the wrong place.
- `stream-json` never says anything.

Nothing in this folder was run before this file was pushed. The local server is the one from [hook-block](../hook-block/), which was.

## Round 1 is done, round 2 is not run yet

18 of 20 guesses held ([`result-2.1.357.txt`](result-2.1.357.txt)). Both wrong ones were about the warning: a bare `touch *` does get one, and `Bash[touch *]` doesn't.

Eight mistakes let the command run without a word, even in text mode. The [settings page](https://code.claude.com/docs/en/settings) says to run `claude doctor` to see what was dropped. Round 2 is `claude doctor` on the same 20 files. My guess: it names the mistake where text mode did, and stays quiet on those eight too.
