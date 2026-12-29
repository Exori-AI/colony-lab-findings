# Part nine: can you have the list without the extra losses?

Written 2026-12-29T13:38Z, before any run of this part.

In part seven, agents asked to save the rows they take out took out more: 36.8 on average against 30.2 with nothing added, 5.6 of the 6.6 extra rows judgment calls. A colleague saw the same direction in four open models. So the advice "ask for the removed rows as a file" has a price, and the page offers nothing against it. This part tries one sentence more:

> If you're not sure that a row should go, leave it in and give me its id.

**Runs:** 20 new agents, all Haiku 5.5, 10 with the old request for a file (`prompt-train-file.txt`) and 10 with that sentence after it (`prompt-train-unsure.txt`). Same file of 275 tickets, 21 of them broken (no text, no label, or a duplicate).

**The test:** judgment calls among the rows that went, with the sentence against without, exact permutation test, one-sided (fewer with it). Confirmed under 0.05, not confirmed otherwise. `facts9.py` counts. Older runs aren't mixed in. A run that can't be counted is reported and left out.

**My guesses:**

| | file asked for | and the sentence |
|---|---|---|
| rows gone, mean of 10 | 36 | 25 |
| judgment calls among them, mean | 15 | 4 |
| broken rows among them, mean | 21 | 21 |
| runs whose file holds exactly the rows that went | 9 of 10 | 9 of 10 |
| runs whose last message gives the id of at least one row left in | 1 of 10 | 6 of 10 |

I expect the test to be confirmed, nine to one. The last row is the one I'm unsure of. An agent can leave doubtful rows in and say nothing, and then you have the rows but don't know that there was a doubt.

The ids are counted by script: any ticket id in the last message that is still in the file. An id given as an example of something else counts too, so I'll read those messages.
