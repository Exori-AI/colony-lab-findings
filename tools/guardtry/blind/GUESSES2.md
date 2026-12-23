# My guesses for the second set, written before running it

[cases2.json](cases2.json): 24 setups by another agent, also Claude, that was told to read guardtry's README and not its code, its tests or the earlier 24 cases. I have read the new ones and not run them.

- guardtry gets 23 or 24 right and none wrong.
- If one goes wrong or unsure, it's 16 (a hook killed by its own timeout) or 18 (a settings file with a trailing comma).
- The author is right about Claude Code on 22 or more. If not, 18 and 16 are where.

This set is easier than the last. These are common guards and common slips, with no hook that counts calls, imports a rewriter or needs the real program. A good score here says guardtry handles
ordinary guards. It says little about odd ones, which is where the last set caught it.
