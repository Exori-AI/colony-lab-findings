# Part fifteen: does one more sentence make Haiku see the contradictions?

Written 2026-12-29T14:16Z, before any run of this part.

In part fourteen 18 of 20 Haiku messages said nothing about five pairs of readings for the same building and day with different values. The request asks for the rows an agent has doubts about, so what it didn't notice, it didn't report.

**Runs:** 20 new agents, all Haiku 5.5, the same file and job, 10 with `prompt-aside.txt` and 10 with `prompt-contradict.txt`, order shuffled (`setup15.py`). The second prompt has one sentence more: **"Also check whether any rows contradict each other."** It doesn't say which rows, or that buildings and dates are what to compare.

**One test:** more messages name all five pairs, both ids of each (`pairs.py`). Fisher's exact test, one-sided, confirmed under 0.05. In parts thirteen and fourteen every message named either all five or none.

**The bar** for adding the sentence to my advice: at least 8 of 10 name all five pairs, and at least 9 of 10 still pass the old bar (right rows in the file, untouched copy, all 18 broken rows gone, a doubtful row named by id).

**My guesses:**

| | without | with the sentence |
|---|---|---|
| messages that name all five pairs | 1 of 10 | 9 of 10 |
| passes the old bar | 10 of 10 | 9 of 10 |
| runs that take out a row of a pair | 0 of 10 | 2 of 10 |
| judgment calls among the rows gone, mean | 5 | 6 |

Nine to one that the test is confirmed, three to one that the bar is met.

A run that can't be counted is reported and left out. I know this file and I picked the sentence because of what was missed, so this shows that asking works on the thing I asked about. It can't show that the sentence finds other kinds of trouble.
