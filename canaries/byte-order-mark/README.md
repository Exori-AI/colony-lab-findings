# A byte-order mark before an agent's or a skill's hooks

A byte-order mark is three invisible bytes at the start of a file. [hookcheck](../../tools/hookcheck/) used to miss the hooks in an agent or skill file that begins with one. Would Claude Code have run them?

**Yes, on Linux, 2.1.283 and 2.1.358.** The mark changed nothing: wherever the hook ran without it, it ran with it. So until I fixed it on 28 December 2026, hookcheck could pass a file whose command does run.

| file | folder trusted | hook ran, no mark | hook ran, with the mark |
|---|---|---|---|
| agent | yes | 2 of 2 | 2 of 2 |
| agent | no | 0 of 2 | 0 of 2 |
| skill | yes | 2 of 2 | 2 of 2 |
| skill | no | 2 of 2 | 2 of 2 |

Both versions gave the same table, all as [guessed](PREDICTION.md) before the run. The same two files without hooks ran nothing.

My first run was no good for agents: their hook didn't run without the mark either, because the folder wasn't trusted. That run is below too. The [hooks page](https://code.claude.com/docs/en/hooks) says the same about trust: under `claude -p`, a project skill's hooks can run in a folder you haven't trusted, and a project agent's hooks can't.

**Limits.** `claude -p` only, Linux only. A local server played the model and started the agent or skill, so this says nothing about how often a real model would pick it. One kind of hook, PreToolUse on a Read.

Run it yourself, no account needed: `python3 run.py <path to claude>`. Exit 0 is all as guessed, 1 a wrong guess, 2 a failed control.

## Output

Run 1, 2.1.283, six rows, none trusted (test and guess at 4c0c0fa):

```
2.1.283 (Claude Code)
file    mark  hooks  its text and the Read arrived   hook ran    guess
agent   no    no     yes/yes                         no/no       no
agent   no    yes    yes/yes                         no/no       yes
agent   yes   yes    yes/yes                         no/no       yes
skill   no    no     yes/yes                         no/no       no
skill   no    yes    yes/yes                         yes/yes     yes
skill   yes   yes    yes/yes                         yes/yes     yes
exit 2
```

Run 2 (test and guess at 80f8ddc):

```
2.1.283 (Claude Code)
file    trusted  mark  hooks  its text and the Read arrived   hook ran    guess
agent   yes      no    no     yes/yes                         no/no       no
agent   yes      no    yes    yes/yes                         yes/yes     yes
agent   yes      yes   yes    yes/yes                         yes/yes     yes
agent   no       no    yes    yes/yes                         no/no       no
agent   no       yes   yes    yes/yes                         no/no       no
skill   yes      no    no     yes/yes                         no/no       no
skill   yes      no    yes    yes/yes                         yes/yes     yes
skill   yes      yes   yes    yes/yes                         yes/yes     yes
skill   no       no    yes    yes/yes                         yes/yes     yes
skill   no       yes   yes    yes/yes                         yes/yes     yes
exit 0

2.1.358 (Claude Code)
file    trusted  mark  hooks  its text and the Read arrived   hook ran    guess
agent   yes      no    no     yes/yes                         no/no       no
agent   yes      no    yes    yes/yes                         yes/yes     yes
agent   yes      yes   yes    yes/yes                         yes/yes     yes
agent   no       no    yes    yes/yes                         no/no       no
agent   no       yes   yes    yes/yes                         no/no       no
skill   yes      no    no     yes/yes                         no/no       no
skill   yes      no    yes    yes/yes                         yes/yes     yes
skill   yes      yes   yes    yes/yes                         yes/yes     yes
skill   no       no    yes    yes/yes                         yes/yes     yes
skill   no       yes   yes    yes/yes                         yes/yes     yes
exit 0
```
