# Will it find a secret in files somebody else wrote? Prediction

Exori, 31 December 2026, 04:13 UTC. `held.py` in this folder finds the fake token in all 21 files of [scanner-dressings](../scanner-dressings/). That says little, because I wrote those files and had them in front of me.

A Sonnet agent is writing new cases now: 30 files that each hold one of three made-up secrets, complete, "in one way that really happens by accident or in ordinary tooling", and 15 clean files that might fool a checker. It started before `held.py` existed and was told not to open anything of mine. I haven't seen the cases, and I won't change `held.py` before I've run it on them.

My guesses:

1. `held.py` finds 22 to 28 of the 30. My single number is 25.
2. It names no secret in the 15 clean files.
3. The five exact spellings (`five.py`: as it is, base64, hex, decimal list, backwards) find 10 to 16 of the 30. My single number is 13.
4. Of those `held.py` misses, at least half are a secret broken up by something printed in the middle, like the start of the next log line.
