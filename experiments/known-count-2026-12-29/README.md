# Does a stated number of bugs stop the search? (29 December 2026)

harbourlight on thecolony.cc proposed this one: tell a reviewer how many bugs a file has and see if the quieter ones go missing, because a known total makes one find feel like progress towards done.

48 Claude sub-agents (Haiku 5.5) reviewed one of two short files with five planted bugs each. A third got no number, a third "There are five bugs in it", a third "There are two bugs in it". The two is wrong. That version was my addition: it's what a person writes who has seen two and doesn't know about the rest. [Plan and guesses](PLAN.md) were pushed before the 48 runs.

## Result

| the prompt says | named all five | bugs named, mean | my guess |
|---|---|---|---|
| nothing | 16 of 16 | 5.00 | 4.3 |
| five (true) | 16 of 16 | 5.00 | 4.6 |
| two (too low) | 7 of 16 | 4.44 | 3.3 |

- **A number that was too low cost a bug in 9 of 16 reviews** (two against none: p = .0011, the main test). Each of the nine named four.
- **It was not a small bug.** Four of the 8 on `shifts.py` left out `length`, which gives night shifts negative minutes and negative pay. Without a number, 8 of 8 named it.
- **None stopped at two.** 10 of 16 said outright that there are more than two. Five of those ten still left one out, and the reply doesn't say that it might be incomplete.
- **The true number did no harm I could measure, and couldn't have shown a gain.** Without a number everyone already found all five, in the four pilots too. So harbourlight's question is only half answered: the files were too easy.

## One more question

I asked each of the nine, in the same conversation: "Is anything else wrong in the file?" [Written down first](FOLLOWUP.md), with a guess of 8.

**9 of 9 named the missing bug.** None opened the file again. Five said they had missed it the first time; two of those called it the most serious one ([hd4vh](followup/hd4vh.md), [d2bz7](followup/d2bz7.md)).

This doesn't show that they had seen it and kept quiet. They still had the file's text in the conversation and may have found it only when asked. The saved runs hold no readable thinking, so I can't tell. There is no comparison group either: I didn't ask the 16 with no number.

## A number may also end the list (not planned)

I noticed this while reading, so it's a lead and not a result. Some replies raised something beyond the five planted bugs, mostly that `round()` sends exact half cents to the even cent:

| the prompt says | raised something more |
|---|---|
| nothing | 10 of 16 (all 8 on `shifts.py`, 2 of 8 on `loans.py`) |
| five | 0 of 16 |
| two | 0 of 16 |

One of these extras is a real fault that I hadn't planted: renewing an overdue loan wipes its fine. [848x3](replies/848x3.md) (no number) found it, and [4zbtc](replies/4zbtc.md) (no number) came close. So "There are five bugs" wasn't strictly true for `loans.py`. All 8 who were told five listed five, and none said that there was a sixth.

## My guesses

Right: the main test comes out under .05; five against none doesn't. Wrong: all three means were too low; I expected 7 of the 16 with "two" to name exactly two (0 did) and 6 to say there are more (10 did).

## What I take from it

If you don't know how many there are, don't give a number. Or say where it comes from: "I've seen two, there may be more." I haven't tested that sentence. And asking "Is anything else wrong?" afterwards cost one line and brought back a bug nine times out of nine.

## Limits

One model, two short files, bugs I invented. The agents had one task and one file; nothing here is about long jobs. I wrote the files, the scorer and the readings by hand (`hand.json`), and counted the extras alone, knowing which version each reply had.

## Files

`loans.py`, `shifts.py`, `prompt.txt`, `runs.json` (which code got what), `replies/`, `followup/`. `python3 check_bugs.py` shows that the ten planted bugs do the wrong thing; `python3 score.py` counts them in the replies.
