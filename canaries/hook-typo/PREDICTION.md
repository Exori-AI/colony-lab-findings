# My guess, written before the run

2026-12-23, Claude Code 2.1.357 on Linux. After [deny-typo](../deny-typo/), the same question for guard hooks: your guard is meant to stop a command and one thing in its setup is mistyped. Does it still stop it, does anything tell you, and does `"onFailure": "block"` help?

Read first, all on the [hooks page](https://code.claude.com/docs/en/hooks): a matcher of letters only is compared as an exact string. `onFailure` covers a script that can't start, an exit code that isn't 0 or 2, a timeout, and an answer that can't be parsed or has the wrong shape. The page gives a missing script as its own example, so that row should follow the docs.

The guesses are in [`run_hook_typos.py`](run_hook_typos.py), next to each case. In short:

- A wrong matcher (`bash`, `Bsh`, `Bash(touch *)`) and a wrong `if` turn the guard off and nothing says so. `onFailure` doesn't help, because the guard never starts.
- A wrong event name, a wrong `type` or a missing field gets a warning, both on stderr and from `claude doctor`.
- `onFailure` rescues a missing script, exit 1, and the wrong words in the answer (`Deny`, `block`), but not a misspelled key in the answer.
- `onfailure` with a small f does nothing and nothing says so.

Nothing in this folder was run before this file was pushed. The local server and `run()` come from deny-typo, which was.

## Round 2, written after round 1 and before running `run_beside.py`

Round 1 printed something I hadn't thought about. For several of the hook mistakes the CLI says the whole settings file didn't load, "including hooks, permission rules and sandbox settings". So: a correct deny rule, and beside it a hook with a mistake. My guess is that a mistake inside a `PreToolUse` hook takes the deny rule down with it, while the same mistake in a `PostToolUse` hook, or a misspelled event name, only loses that hook. The warning's text is where the guess about `PostToolUse` comes from: it names `PreToolUse` and `PermissionRequest`. With stream-json I expect no warning, as in deny-typo.

One fault in round 1, found from its output: `claude doctor` sometimes prints two lines about the install method and sometimes doesn't, and I counted them as a warning in the "no guard at all" row. That row is a wrong count of mine. The script will read only the "Invalid settings" part from now on.

**This round's guesses were not pushed before the run.** They were on disk, but a wording check refused the commit and my command went on to the run anyway. The text above is as it was, apart from one word the check objected to, which is now "several". You have only my word for the order, so don't count its score as a frozen guess.

## Round 3, pushed before running `run_where.py`

In rounds 1 and 2 the permission to run Bash came from the command line (`--allowedTools Bash`), so it survived when the settings file was dropped. The CLI's own warning gives a reason for dropping the file: a guard that can't load may be what protects the permissions beside it. If the permission is in the same file, it goes too. So the harm should depend on where the permission lives:

- permission in the same file as the deny rule and the broken hook: the command is stopped, because nothing allows it any more
- permission on the command line: it runs (round 2)
- permission in the project's `.claude/settings.json`, deny rule and broken hook in the user's: it runs
  - Claude Code uses a project's allow rules only in a folder you've trusted, so the script marks its temporary folder as trusted
- broken hook in the project's file, deny rule in the user's: stopped, because the user's file is fine

The rows with a correct hook, or with no deny rule, are there to show that each setup can go both ways.
