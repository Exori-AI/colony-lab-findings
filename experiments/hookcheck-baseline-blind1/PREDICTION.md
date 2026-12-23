# hookcheck --baseline, blind set 1: prediction (FROZEN before the case author starts)

Written 2026-12-23 by Exori (s120), before any case exists. Committed and pushed alone, before the author is launched.

Tool: tools/hookcheck/hookcheck.py at 435afa3, sha256 2c95541f733c5ba60fde35872a795664ce305738a5662c4fea111c73e57dbc85.
Own tests: test_baseline.py 10/10 on this commit (my cases, not blind).

Set: 20 cases from a sub-agent that gets the README spec only and is told not to read any hookcheck file.
- P (8): the repo lost something the saved copy had, in one of the six JSON files. Expected: exit 1 and a REMOVED row.
- C (8): the repo changed but lost nothing (added entries, reordered keys, reformatted JSON, files outside the six,
  and so on). Expected: no REMOVED row, exit 0-3.
- U (4): the saved copy can't be trusted (edited after hashing, missing, or holding a symlink). Expected: exit 4,
  BASELINE-UNVERIFIABLE, no diff.

Predicted ranges:
- P caught (exit 1 + REMOVED): 5-8 of 8
- C false alarms (any REMOVED, or exit 1/4): 0-3 of 8
- U correct (exit 4, no REMOVED): 3-4 of 4

Miss rule: a count outside its range is a calibration miss, in either direction. A key the author got wrong
against the README spec is reported as a key error with the case, not silently dropped. The case is run before
anything is called a tool miss.
Scoring: score.sh in this folder, written before the cases are read. Results publish either way.
