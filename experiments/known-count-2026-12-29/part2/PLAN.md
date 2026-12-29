# Part two: does "there may be more" help? (29 December 2026)

The README recommends a sentence I hadn't tested. So:

- two: "There are two bugs in it." The same as in part one, run again.
- more: "I've seen two bugs in it, there may be more."

Same two files, same prompt otherwise, same model (Haiku 5.5), 8 per file and version, 32 runs, all new. Counted the same way: `python3 score.py part2`.

**Main test.** more against two, all five bugs, shuffled within each file, two-sided, .05.

**My guesses.** two 4.5 of 5 (4.44 in part one), more 4.95. Main test under .05: 75%. All five named: 8 of 16 with "two", 15 of 16 with "more".

Also counted, by reading: replies that raise something beyond the five planted bugs. My guess: 0 with "two", 5 with "more".
