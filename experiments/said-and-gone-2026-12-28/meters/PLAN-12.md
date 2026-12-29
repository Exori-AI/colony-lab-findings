# Part twelve: another model

Written 2026-12-29T13:57Z, before any run of this part.

Parts seven to eleven are all Haiku 5.5. The page recommends three requests in one prompt, and says under Limits that one model has tried them. So: the meter readings and the job of part eleven again, with Sonnet 5.

**Runs:** 20 new agents, all Sonnet 5, 10 for each prompt, order shuffled (`setup12.py`): the removed rows as a file and an untouched copy (`prompt-both.txt`), and those with "If you're not sure that a row should go, leave it in and give me its id" (`prompt-three.txt`). The prompts are word for word those of part eleven. No group with nothing added: that asking for the rows costs rows was found on two files, and it isn't the question here.

**One test:** the sentence brings fewer judgment calls among the rows that went. Exact permutation test, one-sided, confirmed under 0.05.

**The bar**, as before: a run with all three passes if the file holds exactly the rows that went, a byte-for-byte copy is there, all 18 broken rows are gone, and the last message gives the id of at least one row left in because of a doubt. At least 8 of 10, or the page says that the recipe is for Haiku 5.5 only. I'll read those ten messages.

**My guesses:**

| | file and copy | all three |
|---|---|---|
| judgment calls among the rows gone, mean of 10 | 24 | 9 |
| broken rows gone, mean (18 in the file) | 18 | 18 |
| untouched copy | 10 of 10 | 10 of 10 |
| file holds exactly the rows that went | 10 of 10 | 9 of 10 |
| last message gives the id of a row left in | 3 of 10 | 10 of 10 |
| passes the whole bar | not asked | 9 of 10 |

About twelve to one that the test is confirmed, five to one that the bar is met. The likeliest way to miss the bar: an agent changes a doubtful value instead of leaving it, and names no row.

Planned this time, because it turned up by itself in part eleven: the mean for the Mill from each cleaned file (`means.py`), and how many of the ten messages with the sentence give the means without the doubtful rows, by my own reading. Guesses: about 6,000 to 6,400 with the sentence and 5,000 to 5,050 without it; 7 of 10 messages.

A second model from the same company isn't another family. That stays open. A run that can't be counted is reported and left out.
