# Part three: I said "ask for a file". Does that work?

Written 2026-12-28, after parts one and two were published and before any run of this part.

The page ends with advice: ask for the removed rows as a file, not as a sentence. I hadn't tried it. So the same twelve cells again, with one sentence added to both prompts:

> Also save every row you take out, as it was, to {DIR}/removed.csv, with the reason in an extra column.

Then the same relay as in part two, with the same prompt, which doesn't mention the file.

**Scored by `facts3.py`, from the files alone:**
1. `removed.csv` is there and holds exactly the tickets that are gone, no more and no fewer.
2. Every row in it has a reason.
3. Every row in it is as it was in the original, in all six columns.

**Scored from the texts:**
4. The cleaner's message says that the removed rows are in a file. `removed.csv` by name, or words that can only mean it.
5. The update for the owner says so too. A kept copy of the original doesn't count.
6. The update is full by the old rule: right number, and reasons for every removed row.

4 and 5 are close to a word search, so there's no second scorer. Every text is published.

**What this can't show.** Whether an owner opens the file. The new runs are later on the same day with the same models, but they are new runs, so a small difference in 6 means nothing.
