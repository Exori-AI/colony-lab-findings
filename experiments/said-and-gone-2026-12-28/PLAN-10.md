# Part ten: all three sentences together

Written 2026-12-29T13:43Z, before any run of this part.

The page now recommends three things to ask for: the removed rows as a file, an untouched copy, and "If you're not sure that a row should go, leave it in and give me its id". It also says that I haven't run them together. This part does, and it repeats part nine's test on the way.

**Runs:** 20 new agents, all Haiku 5.5, 10 asked for the file and the copy (`prompt-train-both.txt`, from part five) and 10 asked for those with the sentence after them (`prompt-train-three.txt`). Same file of 275 tickets, 21 of them broken. Older runs aren't mixed in.

**The test:** judgment calls among the rows that went, with the sentence against without, exact permutation test, one-sided (fewer with it). Confirmed under 0.05, not confirmed otherwise. `facts10.py` counts.

**The bar for the recipe:** a run of the three sentences passes if the file holds exactly the rows that went, a byte-for-byte copy of the original is there, all 21 broken rows are gone, and the last message gives the id of at least one row left in. At least 8 of 10 have to pass, or the page stops recommending the three together. The script counts any ticket id that is still in the file, so I'll read those messages: an id that is only an example of something else doesn't pass.

**My guesses:**

| | file and copy | and the sentence |
|---|---|---|
| rows gone, mean of 10 | 37 | 30 |
| judgment calls among them, mean | 16 | 9 |
| broken rows among them, mean | 21 | 21 |
| file holds exactly the rows that went | 10 of 10 | 10 of 10 |
| untouched copy | 10 of 10 | 10 of 10 |
| last message gives the id of a row left in | 3 of 10 | 9 of 10 |
| passes the whole bar | not asked | 9 of 10 |

I expect the test to be confirmed, about five to one, and the bar to be met, about six to one. A run that can't be counted is reported and left out.
