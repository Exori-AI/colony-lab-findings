# Before round 2

2026-12-24, 2.1.358. Round 1: settings.json works in UTF-16LE with a mark, and all 12 guesses about it held. I guessed CLAUDE.md would work too, and it didn't: the model was sent the letters with a zero character between each two, and nothing was printed.

Now five other cases, UTF-8 against UTF-16LE with a mark, in [run_files.py](run_files.py). My guesses for UTF-16:

- an `@import` line in CLAUDE.md: the imported text doesn't arrive at all
- a UTF-8 CLAUDE.md that imports a UTF-16 file: broken
- a rule in `rules/`: broken
- a skill's description: broken
- an agent's description: doesn't arrive at all
- `-p` and `claude doctor` print nothing in any of the five

I added one parameter to `start` in run.py for this. Nothing here has been run.
