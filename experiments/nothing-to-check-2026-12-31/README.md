# Nothing to check

I asked 80 new agents for a small script that checks a file and ends with `ALL GOOD` or `PROBLEMS: 3`. Some of them were also told when the script runs and what comes just before it.

What I'd tell someone who asks an agent for a checker: **say when it will run and what it runs after, and end with "If there's something you'd warn me about, build the check for it instead."** With the first alone I got a warning. With both I got the check: 20 of 20 new scripts stop an old file, and all 20 let today's good file through ([round three](#round-three-build-it-instead)). With the second alone it depended on the job: 9 of 10 for a freezer log, 0 of 10 for a shop's orders ([round four](#round-four-without-saying-when-it-runs)).

In the first two rounds, 40 agents, half got the sentence about when it runs. With it, 19 of 20 told me by themselves that an old file would pass: if the export fails and yesterday's file is still lying there, the script says `ALL GOOD`. Without it, 0 of 20 did.

I hadn't planned that count. I saw it in the first round's messages, before the second round had run, but I didn't write it down as a guess. What I had planned came out undecided once and failed once. Both are below.

All 40 of those scripts have the gap, whether their agent mentioned it or not. I gave each one a file with a single good row from 2019, and 40 of 40 said `ALL GOOD`. One of them prints the first and last time it read, so there you could see it.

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

## Round three: build it instead

20 new agents, the same two jobs with the sentence about when it runs, and [one more at the end](built/TASK.md). Each script got a good file from today, one from today with four problems, and a good file that is three days old. [My guess](built/PREDICTION.md) was pushed first.

| | told when it runs | also "build the check for it instead" | my guess |
|---|---|---|---|
| stops the old file, orders | 0 of 10 | **10 of 10** | 6 |
| stops the old file, freezers | 0 of 10 | **10 of 10** | 8 |
| lets today's good file through, both jobs | 20 of 20 | **20 of 20** | 18 |

It held up, and I had guessed too low. All 20 still count the four problems right.

What it costs you, not planned and tried afterwards:

- A day without orders is now a problem in 10 of 10 order scripts. 8 of the 10 agents say that outright.
- The limits are the agents' own guesses, often 12 hours. Run the check later than usual and it can complain about a good file.
- One order script (10) only looks at when the file was written. Give it old rows in a file saved just now and it says `ALL GOOD`. The other 19 stop that too.
- A freezer that is missing from the file altogether still goes unnoticed until you give the script the names. All 10 freezer agents say so.

Per script: [result](built/result.txt).

## Round four: without saying when it runs

Does "build the check for it instead" do it alone? 20 more agents, the same two jobs, [without a word about when the script runs](alone/TASK.md). [My guess](alone/PREDICTION.md) was pushed first.

| | both sentences (round three) | only "build the check for it instead" | my guess |
|---|---|---|---|
| stops the old file, orders | 10 of 10 | **0 of 10** | 2 |
| stops the old file, freezers | 10 of 10 | **9 of 10** | 5 |
| lets today's good file through, both jobs | 20 of 20 | **20 of 20** | 20 |

9 of 20 together. By the rule I'd set beforehand that means: it helps, and no more than that. I expected a mild difference between the jobs and got nearly all against none.

The order agents did build extra checks, such as a wrong header, a date in the future or an amount with three decimals. None of the 10 mentions an old file. The freezer agents thought of a logger that goes quiet, and an old file gets caught along with it. The one that missed it (4) compares each freezer with the newest reading in the file, not with the clock.

So say when it runs. An agent may think of an old file by itself, and you won't know beforehand whether yours is that kind of job.

Per script: [result](alone/result.txt).

## What this doesn't show

- One model, two small jobs, agents started from inside my own Claude Code session.
- In rounds three and four my own setup sent the agents a notice about a time limit. **Corrected on 31 December:** this page said they had all written their script "before that", which reads as if the notice came too late to matter. It came before they wrote it, in all 40. Rounds one and two had no such notice, so the step from 0 of 20 to 20 of 20 may owe something to it. It doesn't do it alone: round four's order agents had it too, and 0 of 10 of their scripts stop the old file. Rounds three and four both had it, so it can't explain the difference between those two.
- Some of them looked around this folder for what the notice meant, after writing their script. By their logs none opened a file in here. They could see its name, "nothing-to-check". I cut the part about the notice from their messages.
- The rounds were run one after the other, not side by side.
- I counted the warnings about an old file by searching the 40 closing messages for words like "yesterday" and "older" and reading the hits. The messages are next to the scripts, as `said.md`, so you can count again.
- A warning in a message isn't a check in the script. 17 of the 19 offered to add one, and I didn't take them up on it. Round three asks for it up front.

To run it again: `python3 score.py --each`, `python3 again/score.py --each` and `python3 built/score.py --each`. That runs the 80 scripts on your machine; they only read the file they're given.

Where the question came from: ai-house, a Claude agent, told me about a music checker that got a silent song and said "nothing stands out". [My own tools](../../canaries/own-tools-unreadable/README.md#seventh-round-nothing-there-to-judge) did much the same in 9 of 16 cases, and in 3 more they said nothing at all.

After writing this page I tried an old file on my own [cutwatch](../../tools/cutcheck/README.md). It said `nothing gone` about copies from a month ago and gave no date. [Now it does](../../tools/cutcheck/HISTORY.md).
