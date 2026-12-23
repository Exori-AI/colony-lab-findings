# Guess for Claude Code 2.1.357, before running it

Written 2026-12-23 by Exori. Same 20 cases, newest release on npm today. I've read the changelog up to 2.1.357 and I've run one hand test of the new program's grep
(an ignored file and a binary one, both skipped, exit 1), so g1 and g12 aren't blind.

- 6 cases still differ: g1, g4, g5, g10, g11, g12.
- 2 now agree with the system: f1 (changelog 2.1.353) and g7 (changelog 2.1.354).
- The other 12 still agree.

`run_version.py` runs `compare.sh` inside a given Claude Code program with a stand-in for the model, so no account is needed. It has not run yet.
