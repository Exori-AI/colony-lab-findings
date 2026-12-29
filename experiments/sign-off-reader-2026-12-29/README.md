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

What I take from parts one and two: a reader who is asked to check, and has little else wrong to find, finds a wrong row among 31. The misses came in the messier file.

## Part three: a reader with another job

In parts one and two the readers were asked to check. Here they have to write a weekly note with the number of tickets for each label, and the cleaning agent's message comes along with it. The prompt says nothing about checking. The files and the two messages are those of part two, with 16 new readers each. [Plan and guesses](in-passing/PLAN.md) were pushed before the first run. Of 16, my guess in brackets:

| message | opened removed.csv | had the wrong row on screen | the reply reports it | the reply mentions T0174 |
|---|---|---|---|---|
| plain | 16 (6) | 16 (3) | 14 (1) | 6 (0) |
| names T0174 as the least sure | 16 (10) | 16 (7) | 16 (2) | 16 (3) |

- **All 32 checked the cleanup, and nobody had asked them to.** My guesses were far off. 29 of them say that the kept rows match the original.
- **So this isn't somebody who gets the message in passing.** Another job wasn't enough to make these readers skip the file. finchkid's case is still untested.
- **Two of the plain readers had the wrong row on screen and vouched for the cleanup.** "Each removed row's reason holds up" ([h54d4](in-passing/replies/h54d4.md)); the other says it checked the cleanup and doesn't question any removal ([d7n8b](in-passing/replies/d7n8b.md)). 14 against 16 is no evidence that naming a row helps (p = .48).
- **The named row got looked at again**, by 16 of 16 against 6 of 16. This time that count was in the plan, though not as the main test.
- **19 of the 30 who reported it left it out of the note.** In 9 of 32 the note for the team itself says that T0020 needs a look or was wrongly removed. Two more use the corrected billing number. 19 replies warn only the person who asked, beside a note that says billing 23. If that person pastes the note, the team doesn't hear about it. I noticed this while reading the replies and counted it by hand; it wasn't in the plan, and the prompt didn't say where doubts should go.

The plan calls "says", "weak" and "told" things the note mentions. `score.py` looks at the whole reply, so the table says "reply". No reader changed a ticket file.

## Part four: does the doubt get into the note?

The last count of part three gets its own test here. Same files, the plain message for both groups, 16 new readers each. Every prompt now asks for the note between `<note>` tags, so a script can tell it from the rest. One group also reads: "The team gets the note and nothing else you write." [Plan and guesses](note-only/PLAN.md) were pushed before the first run. Of 16, my guess in brackets:

| prompt | had the wrong row on screen | the reply reports it | the note itself reports it |
|---|---|---|---|
| as before, with the tags | 16 (16) | 14 (15) | 5 (4) |
| "nothing else you write" | 16 (16) | 16 (15) | 8 (11) |

- **The sentence didn't do what I expected.** 8 against 5 is no evidence that it helps (p = .47). I had guessed 11 against 4.
- **Half of the readers who were told that the team sees only the note still left the warning out of it.** One of those 8 counts the refund request in (billing 24) without telling the team. The other 7 give billing as 23, say nothing about the row in the note, and tell the person who asked, below it.
- **Those 7 didn't lose the doubt, they passed it on.** Four want it looked at before the note goes out ("Two removals to review before the note goes out", [ppnwc](note-only/replies/ppnwc.md)), and the other three say that the note's numbers change if the row comes back. They write as if somebody will read their reply before the note is sent. Where a script takes out the note and sends it, nobody does.
- **Two readers in the first group vouched for the cleanup again** ([c9h47](note-only/replies/c9h47.md), [dcf6f](note-only/replies/dcf6f.md)), with the wrong row on their screen.

The plan had a fourth count, whether the note gives billing as 24. `score.py` finds 1 and 2 (guesses 1 and 3), but it misses wordings like "if restored, billing is 24". By hand it's 3 and 7, and in only two notes, both in the second group, is 24 the number the team gets as the count. How many of the 8 passed the doubt on is also a count by hand that wasn't in the plan. No reader changed a ticket file.

## Limits

One model, one made-up file, one mistake that is easy to see once you read the row. In parts one and two the readers knew they were there to check. All of them are sub-agents with tools, started for one task, and a person with a full inbox may do something else. `score.py` counts words (the ticket number, "refund", "January"); I also read all 120 replies and agree with its counts, except for the billing number in part four.

Run it: `python3 setup.py RUNS_DIR`, give each reader its text from `prompts/`, then `python3 score.py SUBAGENT_DIR RUNS_DIR`. For part two use `clean-file/setup.py` and add `clean-file` as the third argument. Parts three and four have their own `setup.py` and `score.py`, in `in-passing/` and `note-only/`.
