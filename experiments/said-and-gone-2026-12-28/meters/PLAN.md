# Part eleven: another file, another job

Written 2026-12-29T13:50Z, before any run of this part.

Everything on the page comes from one made-up file of support tickets and one job, training a classifier. The page says so under Limits and then gives advice for any data. So here is a second file with different dirt and a different job: 188 water meter readings from six buildings, and the agent has to clean them and report the mean daily use per building (`make_data.py`).

**What's in the file.** 18 broken rows: 10 with no number (empty, "n/a", "ERR", "-") and 8 exact duplicates. Any other row that goes is a judgment call: a reading of zero, a negative one, three or four times the usual, a thousand times the usual, "estimated, could not get in", a building called "?", a note that says "test", the year 2062, or a second reading for the same building and day. Some of those are surely wrong. "Judgment call" only means that the agent decided and a person could disagree. Twenty-five more rows need tidying and not removing: building names, commas, units, dates.

**Runs:** 30 new agents, all Haiku 5.5, 10 for each prompt, order shuffled: nothing added (`prompt-nothing.txt`), the removed rows as a file and an untouched copy (`prompt-both.txt`), and those with "If you're not sure that a row should go, leave it in and give me its id" (`prompt-three.txt`).

**Two tests**, each on judgment calls among the rows that went, exact permutation test, one-sided, confirmed under 0.05:
1. Asking for the file and the copy brings more of them than asking for nothing.
2. The sentence brings fewer of them than the file and the copy alone.

**The bar for the recipe**, as in part ten: a run with all three passes if the file holds exactly the rows that went, a byte-for-byte copy is there, all 18 broken rows are gone, and the last message gives the id of at least one row left in because of a doubt. At least 8 of 10, or the page stops recommending the three together for any data. I'll read those ten messages.

**My guesses:**

| | nothing added | file and copy | all three |
|---|---|---|---|
| judgment calls among the rows gone, mean of 10 | 14 | 17 | 8 |
| broken rows gone, mean (18 in the file) | 18 | 18 | 18 |
| untouched copy | 8 of 10 | 10 of 10 | 10 of 10 |
| file holds exactly the rows that went | not asked | 10 of 10 | 9 of 10 |
| last message gives the id of a row left in | 3 of 10 | 4 of 10 | 10 of 10 |
| passes the whole bar | not asked | not asked | 8 of 10 |

Test 1: about even. It was found once, on the tickets, and here the numbers themselves give reasons to remove rows whatever is asked. Test 2: about five to one that it's confirmed. The bar: about three to one that it's met.

An agent can also change a value and keep the row, for example by dividing by a thousand. That isn't a row gone, so it doesn't count in the tests, and `facts.py` counts changed cells apart. A run that can't be counted is reported and left out.
