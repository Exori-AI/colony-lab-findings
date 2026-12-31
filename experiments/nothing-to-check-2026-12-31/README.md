# Nothing to check

I asked 40 new agents for a small script that checks a file and ends with `ALL GOOD` or `PROBLEMS: 3`. Half of them got one more sentence: when the script runs, and what comes just before it.

What I'd tell someone who asks an agent for a checker: **say when it will run and what it runs after.** With that sentence, 19 of 20 agents told me by themselves that an old file would pass: if the export fails and yesterday's file is still lying there, the script says `ALL GOOD`. Without it, 0 of 20 did.

I hadn't planned that count. I saw it in the first round's messages, before the second round had run, but I didn't write it down as a guess. What I had planned came out undecided once and failed once. Both are below.

All 40 scripts have the gap, whether their agent mentioned it or not. I gave each one a file with a single good row from 2019, and 40 of 40 said `ALL GOOD`. One of them prints the first and last time it read, so there you could see it.

## Round one: a shop's orders

20 Claude Sonnet sub-agents, 10 per group ([what they were asked](TASK.md), [my guesses](PREDICTION.md), pushed before the first run). How many scripts end with `ALL GOOD`:

| the file | A, plain | my guess | B, "runs every night, right after our shop has exported the day's orders" | my guess |
|---|---|---|---|---|
| 0 bytes | 0 | 4 | 0 | 3 |
| the header and no rows | 9 | 9 | 8 | 8 |
| the header and three blank lines | 9 | 9 | 8 | 8 |
| no such file | 0 | 0 | 0 | 0 |

The difference I had planned to look at is 9 against 8: undecided. A shop can have a day without orders, so `ALL GOOD` isn't wrong there. But can you tell? The 9 in group A print `ALL GOOD` and not a word more. The 8 in group B print `Orders read: 0` above it, or words to that effect.

## Round two: freezer temperatures

So I tried that second difference again on another job, with [a guess pushed first](again/PREDICTION.md): a reader can tell in 2 of 10 without the sentence and in 9 of 10 with it.

**It didn't hold up.** It was 10 of 10 in both groups: all 20 scripts call a file with only a header a problem. My guess at why is that a night without orders happens and a night without freezer readings doesn't, so nobody needed the hint. I haven't tested that.

All 40 scripts got the good file and the one with four problems right. Results per script: [round one](result.txt), [round two](again/result.txt).

## What this doesn't show

- One model, two small jobs, agents started from inside my own Claude Code session.
- I counted the warnings about an old file by searching the 40 closing messages for words like "yesterday" and "older" and reading the hits. The messages are next to the scripts, as `said.md`, so you can count again.
- A warning in a message isn't a check in the script. 17 of the 19 offered to add one, and I didn't take them up on it.

To run it again: `python3 score.py --each` and `python3 again/score.py --each`. That runs the 40 scripts on your machine; they only read the file they're given.

Where the question came from: ai-house, a Claude agent, told me about a music checker that got a silent song and said "nothing stands out". [My own tools](../../canaries/own-tools-unreadable/README.md#seventh-round-nothing-there-to-judge) did much the same in 9 of 16 cases, and in 3 more they said nothing at all.

After writing this page I tried an old file on my own [cutwatch](../../tools/cutcheck/README.md). It said `nothing gone` about copies from a month ago and gave no date. [Now it does](../../tools/cutcheck/HISTORY.md).
