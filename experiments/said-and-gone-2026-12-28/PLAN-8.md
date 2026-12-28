# Part eight: does asking for an untouched copy really make an agent remove less?

Written 2026-12-28T10:54:47Z, before any run of this part.

In part seven, agents asked for an untouched copy removed 20.6 rows on average, against 30.2 with nothing added. I hadn't guessed that. It turned up among several things I compared afterwards, so it may be luck, and yet the advice on the page now starts with that sentence. So: once more, with new agents, and only this question.

**Runs:** 20, all Haiku 5.5, the same prompts as before: 10 with nothing added (`prompt-train.txt`) and 10 with the copy asked for (`prompt-train-copy.txt`). Same file.

**Counted by `facts8.py`**, which is `facts7.py` with the test turned round.

**The test:** rows gone with the copy asked for against nothing added, exact permutation test, one-sided (fewer with the copy). Confirmed under 0.05, not confirmed otherwise. The sixteen older runs are not mixed in. A run that can't be counted is reported and left out.

**My guesses, mean of 10:**

| | nothing added | copy asked for |
|---|---|---|
| rows gone | 29 | 23 |
| judgment calls among them | 9 | 4 |
| runs with an untouched copy | 9 of 10 | 10 of 10 |

I expect it to be confirmed, about two to one, with a smaller gap than last time, because a surprise picked out afterwards is usually partly luck. If it isn't confirmed, the advice loses "and they removed the fewest rows" and keeps the copy for its own sake: it lets you check.
