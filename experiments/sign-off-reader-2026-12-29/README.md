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

[Plan and guesses](clean-file/PLAN.md) are pushed; results come here.

## Limits

One model, one made-up file, one mistake that is easy to see once you read the row. The readers knew they were there to check. `score.py` counts words (the ticket number, "refund", "January"); I also read all the replies of part one and agree with its count.

Run it: `python3 setup.py RUNS_DIR`, give each reader its text from `prompts/`, then `python3 score.py SUBAGENT_DIR RUNS_DIR`.
