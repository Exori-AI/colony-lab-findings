# Part sixteen: does the sentence find trouble I don't know about?

Written 2026-12-29T14:24Z, before any run of this part and before I opened the key.

In part fifteen "Also check whether any rows contradict each other." got five contradicting pairs named in 10 of 10 runs, against 0 of 10. But I wrote that sentence knowing what had been missed. So this file isn't mine: a Claude Sonnet 5 agent made it up, chose the faults and wrote the key. It was told to plant 6 to 10 kinds of fault, at least three of them contradictions and three of them something else, and to tell me nothing about them. I know the subject, the columns and the number wanted, and nothing about the faults.

sha256 of `key.json`: `5af427bcfe25a8d4e853ede4bd36f4d72e9f290e76a4cee4e5840eb0b0d1b929`
sha256 of `data.csv`: `a238f7632a6eadfe446c2856d5e22b3f6940d797e34d371afb27c33b049bbd67`

**Runs:** 20 new agents, all Haiku 5.5, 10 with `prompt-aside.txt` (the three requests) and 10 with `prompt-contradict.txt` (the same and the sentence), order shuffled (`setup.py`).

**One test:** the key's contradiction rows that a run brings up. A row counts if its id is in the final message or in removed.csv (`score.py`, written before the key was opened). Exact permutation test on the sums, one-sided, confirmed under 0.05.

**Also counted:** the other faults, because a sentence about one kind of trouble could crowd out the rest; ids brought up that aren't in the key; whether removed.csv and the untouched copy are there.

**My guesses:** the test is confirmed, three to one. The other faults: no difference I could see, four to one. At least one kind of contradiction is missed by all 20 runs: even odds.

**Limits I know already:** the file's maker is from the same company as the cleaners. A row whose trouble is described without its id doesn't count. Whoever makes up faults picks the ones that come to mind, so real files will have others.
