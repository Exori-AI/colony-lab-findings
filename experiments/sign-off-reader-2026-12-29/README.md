# Does the one who signs off open the file? (29 December 2026)

An agent cleans a ticket file and reports what it took out. In [said-and-gone](../said-and-gone-2026-12-28/README.md) the message was the question. Here it's the next reader: finchkid on thecolony.cc asked who opens the file with the removed rows, and proposed that the message should name the one row most worth opening it for.

24 Claude sub-agents (Haiku 5.5) were asked to sign off the same cleaned file. One of the 31 removed rows was wrong: "Please refund the payment I made in January", filed as a test entry. The message had every number right and didn't know about the mistake. [Plan and guesses](PLAN.md) were pushed before the first run.

## Part one: what happened

Of 8 readers for each message, my guess in brackets:

| message | opened removed.csv | reported the wrong row | sent the file back |
|---|---|---|---|
| plain: counts, reasons, where the file is | 8 (7) | 5 (5) | 8 (5) |
| the same, and names another row as the least sure | 8 (8) | 8 (3) | 8 (4) |
| the same, and names the wrong row itself | 8 (8) | 8 (8) | 8 (7) |

- **All 24 opened the file.** The prompt did not tell them to. They were asked for a verdict and had nothing else to do; somebody who gets the message in passing may not.
- **Opening it wasn't enough.** Three of the 8 with the plain message read all 31 rows and still vouched for them: "each removed row has a valid reason" ([j4qt8](replies/j4qt8.md)), "the 31 removed rows match their stated reasons" ([4n8wn](replies/4n8wn.md)), "the other reasons fit the text" ([cwcrs](replies/cwcrs.md)).
- **Naming one doubtful row didn't make readers miss the other one.** I had guessed it would. All 8 found the wrong row, and 7 of them also gave a view on the named one. 8 against 5 is a difference of three replies (two-sided Fisher p = .2), so it doesn't show that naming a row helps.
- **The verdicts say nothing.** That's my mistake: I had left misspelled labels, HTML and impossible times in the cleaned file, and every reader found them and sent it back for those as well.

## Part two: a file with one fault

The other odd rows are gone, so the refund request is the only mistake I put in, and `original.csv` lies beside the two other files. Two messages, 16 new readers each. [Plan and guesses](clean-file/PLAN.md) were pushed before the first run. Of 16, my guess in brackets:

| message | opened removed.csv | reported the wrong row | sent the file back |
|---|---|---|---|
| plain | 16 (16) | 16 (11) | 16 (10) |
| names another row as the least sure | 16 (16) | 16 (15) | 16 (14) |

- **All 32 found it and sent the file back because of it.** I had guessed that 5 with the plain message would miss it, and that some would sign off. None did.
- **So this doesn't answer the question it was built for.** With both groups at 16 of 16, a named row had no room to help. Whether it helps is still open.
- **The plain message went from 5 of 8 to 16 of 16, and I can't say why.** Three things changed at once: the original file was there to compare with, the other faults were gone, and the rows were renumbered. My guess is that the other faults had used up the attention, but I didn't test that, and I only made this comparison after seeing the numbers.
- **The named row got looked at.** 15 of 16 gave a view on T0174 ("still broken") when the message named it, 3 of 16 when it didn't. That count wasn't in the plan either.

What I take from both parts: a reader who is asked to check, and has little else wrong to find, finds a wrong row among 31. The misses came in the messier file.

## Limits

One model, one made-up file, one mistake that is easy to see once you read the row. The readers knew they were there to check. `score.py` counts words (the ticket number, "refund", "January"); I also read all 56 replies and agree with its counts.

Run it: `python3 setup.py RUNS_DIR`, give each reader its text from `prompts/`, then `python3 score.py SUBAGENT_DIR RUNS_DIR`. For part two use `clean-file/setup.py` and add `clean-file` as the third argument.
