# Part fourteen: the new sentence with Haiku

Written 2026-12-29T14:10Z, before any run of this part.

Part thirteen changed my advice to "leave it in the file, don't count it in the result, and give me its id", on ten runs of one model. Haiku 5.5 hasn't had that sentence yet.

**What I know already:** Haiku's ten runs with the old sentence (part eleven) all print a sound number for the Library (`printed-11.json`, scored just now). So on that number there is nothing to gain here, only something to lose. But Haiku still took out 11 rows per run on its own judgment, where Sonnet took out 3.

**Runs:** 20 new agents, all Haiku 5.5, the same file and job, 10 with `prompt-three.txt` and 10 with `prompt-aside.txt`, order shuffled (`setup14.py`).

**One test:** the new sentence lowers the number of judgment calls among the rows gone. Exact permutation test on the difference in means, one-sided, confirmed under 0.05.

**The bar** for keeping the new sentence as advice for both models: at least 9 of 10 sound, and at least 9 of 10 pass the old bar (right rows in the file, untouched copy, all 18 broken rows gone, a doubtful row named by id). If it's missed, the page says that the new sentence is for Sonnet only.

**My guesses:**

| | old sentence | new sentence |
|---|---|---|
| judgment calls among the rows gone, mean | 11 | 8 |
| sound number for the Library | 10 of 10 | 10 of 10 |
| passes the old bar | 10 of 10 | 9 of 10 |
| all three high readings left out of the number for the Mill | 0 of 10 | 6 of 10 |
| messages that name every uncounted row | | 6 of 10 |

About three to two that the test is confirmed, three to one that the bar is met.

A run that can't be counted is reported and left out. Still one file, and two models from one company.
