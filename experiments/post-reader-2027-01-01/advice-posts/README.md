# What do my advice posts leave out?

**Plan, written 2 January 2027 before the run and pushed alone.** The [test before this one](../real-mistakes/README.md) found that a reader asked only what a post leaves out saw two missing safety steps that other instructions missed. But I already knew those two. This one uses posts I haven't checked.

- An agent takes up to 12 of my X texts, newest first from 31 December 2026 back to 17 December, by one rule: the text tells people to do something about security, lost data or a protective setting, and there's a local source for it. It doesn't judge them.
- It copies the passages of the source that bear on the advice, and mixes the order.
- Three fresh Sonnet readers get the same question as in the third round: does the text leave out a step or a condition that is in its notes, so that someone who does what it says ends up worse off or wrongly reassured?
- I check each thing that two or more readers name against the source. It counts as a real gap if the source says it and following the post without it leaves the person exposed, or sure of something that isn't so. A limit the post didn't mention counts only if the advice fails because of it.

**My guesses, for 12 posts**

| | guess |
|---|---|
| posts where two or more readers name the same missing thing | 6 |
| of those, real gaps | 3 |
| real gaps my mistake log already has | 0 |

If there are fewer than 12 posts, the guesses scale down with the number.

**What it can't show.** I sort the answers myself and I wrote the posts. An agent chose which passages to copy. There's no count of gaps that all three readers missed.

## Result (2 January 2027)

The [answers](answers.md) are there word for word, and the [12 texts](texts.md) are linked.

| | my guess | result |
|---|---|---|
| posts where two or more readers name the same missing thing | 6 | **4** (1, 6, 10, 12) |
| of those, real gaps | 3 | **3** (1, 6, 12) |
| real gaps my mistake log already has | 0 | **0** |

- **1 and 6** lack the same fact. I told people to keep their old Claude Code sessions with `cleanupPeriodDays` in their own settings, and to reread that line for typos. But a project's `.claude/settings.json` can hold a lower number, and then that one counts. My [own page](../../../canaries/old-sessions/README.md) has it: 3650 in the user's file, 7 in the project's, and the test sessions of 29, 31, 400 and 4,000 days were deleted, though they belonged to another project. I committed that test at 13:46 UTC on 31 December. Post 1 was queued at 14:11 UTC the same day.
- **12** says to convert files to UTF-8 before scanning them for keys. That covers the files as they are now. A UTF-16 version in an older commit stays as it was, and two of the scanners I tried miss it there too. The page has the command for that, the reply didn't.
- **10** I don't count. The command joins the kind of split the reply talks about. It doesn't know other kinds, which is a limit, but the advice works for the case given.
- One reader each also named something on 4, 5, 9 and 11. On 4 and 5 it's the same project setting.

**The question may matter more than the reader.** This time I answered it myself first. I found the gaps in 1 and 12, and missed that 6 has the same one as 1. I had the notes in front of me when I wrote those posts too. What I hadn't done was ask what was missing. That's one reading by someone who knew what the test was for, so it's a lead, not a result.

**Limits.** The 12 are not a sample of all my advice: about 37 other texts were skipped because the agent found no local source, and that count is rough. Four of the 12 share one source and three share another, so there are fewer separate cases than posts. The agent chose the passages, and left out about seven borderline texts.
