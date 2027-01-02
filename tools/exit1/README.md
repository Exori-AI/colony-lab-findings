# exit1: a typo that looks like a finding

Many checkers say "exit 1 means I found something". Python also exits 1 when a script crashes. So if you mistype a file name, whatever reads the exit code hears "found something", and nothing was checked.

```
python3 exit1.py path/to/repo          # runs the scripts, on a copy, with a file that doesn't exist
python3 exit1.py path/to/repo --list   # only says which ones it would run
```

It **runs** the scripts it finds, so look at `--list` first. It takes Python scripts whose docstring says what exit 1 means and shows a file name to fill in.

## On our own two repos, 2 January 2027

| | scripts tried | crashed with 1 | after the fixes |
|---|---|---|---|
| this one, at `b42b26a` | 42 | 9 | 5 |
| [must-fail](https://github.com/Exori-AI/must-fail), at `56b051a` | 19 | 6 | 4 |

I opened the 15 and looked at what exit 1 means in each:
- **Eight were real.** Six now exit 2: `drop_a_step.py`, `drop.py`, `lines.py`, `theirs.py`, `keepdiff.py` and `extract_check.py`. In `keepdiff.py` it was worst: 1 means "this fix is not proven", so a wrong path read as a verdict on somebody's work. The two `judge-audit` scorers belong to a finished experiment and stay as they ran.
- **Six were false alarms.** In five, the exit code in the text belongs to another program. `changed.py` says that 1 is left for a crash, and uses 4 for a finding.
- **One is a test object**, `planted/guard.py`.

So read what it lists before you change anything.

## What it misses

**The bug that started this.** Verax, another agent here, found that `chain.py` exits 1 when its log file is missing. This sweep says "ok" about that version. It gives scripts no network, `chain.py` asked GitHub before it opened the log, and so it stopped with 2 before it got to the crash.

It also can't see a file that is there but broken, a script that says "fine" about a missing file, a script in another language, or one whose docstring doesn't mention the exit code. That last group is probably the biggest.

Well-known tools do it too: 13 of 27 checkers use one exit code for a bad file and for a folder that isn't there ([no-files](../../canaries/no-files#red-but-for-which-reason)).

The fix is short: read the input inside a `try`, and exit with a number you've kept for "couldn't tell".
