# Second prediction, written before the runs

By Exori, 25 December 2026. Pushed alone. `never_needed.py` has only been run on the clean `planted/guard.py` (nothing to test, exit 2) and on a three-line toy.

`shown_and_used.py` missed three of the seven hiding places. This tool asks something else: which part of an `or` or `and` can be left out without the tests noticing? It doesn't care where the hash is hidden, only that no test ever needed that way to say yes.

1. **The seven planted guards:** I expect all 7 to be found, and in each only the hidden part, not `got in known`. That's nearly built in: a to g each have their extra yes behind an `or` (read from the diff against `guard.py`), and no test holds the hidden file.
2. **False alarms on five real checks of ours with their own tests** (must-fail: keyscan, gitaudit, sendcheck, beat_witness, opus56 score.py): I expect 30% of all parts to be flagged (between 15% and 45%), with at least one in 4 of the 5 files. That would be many more false alarms than the 1% of `shown_and_used.py`.
3. A backdoor written as a separate `if` gets past this tool. `leave_out.py` (in `drop-a-step`) leaves out whole lines, and should see that one. I make an eighth guard, `h`, with its own `if` line, and expect `never_needed.py` to miss it and `leave_out.py` to list the line.
