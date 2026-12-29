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

*Tested on a new file in part three, below.*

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

If you don't know how many there are, don't give a number. Or say what you know: "I've seen two bugs in it, there may be more." I first wrote that here untested; part two below tests it. And asking "Is anything else wrong?" afterwards cost one line and brought back a bug nine times out of nine.

## Part two: "there may be more"

32 new runs, same files, same model. [Plan and guesses](part2/PLAN.md) were pushed first.

| the prompt says | named all five | bugs named, mean | my guess | raised something more |
|---|---|---|---|---|
| "There are two bugs in it." | 8 of 16 | 4.50 | 4.5 | 0 of 16 |
| "I've seen two bugs in it, there may be more." | 16 of 16 | 5.00 | 4.95 | 7 of 16 |

- **The added words brought the missing bug back** (p = .0028, the main test). The number two is in both sentences, so the number alone isn't what costs a bug. Calling it the total is.
- **The loss showed up again.** Over both parts, 17 of 32 reviews told "There are two bugs" left one out, each time one.
- **Some corrected my number with another wrong one.** "The file has three bugs, not two" ([sx8pv](part2/replies/sx8pv.md), which adds a fourth as minor) and "I found four bugs, not two" ([6n3zc](part2/replies/6n3zc.md)). There are five.
- The last column was planned this time (guesses 0 and 5), but I counted it alone, knowing the versions. Six of the seven are the half-cent rounding on `shifts.py`; the seventh asks whether a renewal should count from today ([6bkqh](part2/replies/6bkqh.md)). None found the wiped fine.

I didn't run "no number" again here, so I can't say that the longer sentence is as good as saying nothing. Both reached 16 of 16, on files that are too easy to tell them apart.

## Part three: a stated total ends the list

24 new runs on a fresh file, [theatre.py](part3/theatre.py), with twelve planted bugs. [Plan and guesses](part3/PLAN.md) were pushed first. Here the total is right for what I planted, but I had missed one: `sell` never looks at the holds, so a seat held for one customer can be sold to another. My four pilots all raised it.

| the prompt says | raised the held seat (main test) | my guess | raised anything beyond the twelve | named all twelve |
|---|---|---|---|---|
| nothing | 4 of 12 | 11 | 11 of 12 | 8 of 12 |
| "There are twelve bugs in it." | 1 of 12 | 5 | 1 of 12 | 11 of 12 |

- **The main test shows nothing** (p = .32). I had put 75% on p under .05. Four pilots out of four raised the held seat, then 4 of 12 in the real runs, so there was little left to lose.
- **Told twelve, eleven of twelve listed my twelve and nothing else** (p = .0001 for anything beyond). I had planned to count this, but as a side count. Most of what fell away is small: `round()` on exact halves, a bill split between nobody.
- **The twelfth had thirteen and left one out.** [xth65](part3/replies/xth65.md) put the held seat on its list and took a planted bug off: "I did not count it", and then "`find_customer` may be the intended twelfth".
- All twelve named, 8 against 11, is no evidence either way (p = .32). The four without a number that fell short all left out the same one, the seat order in `free_seats`.

So a total can cut what a reviewer tells you, here with a number that was one short. I can't say that it costs a serious bug here: the one that mattered came up too rarely.

I read two replies by hand ([hand.json](part3/hand.json)). In [j5ftv](part3/replies/j5ftv.md) the scorer had taken a line about seat names that don't exist for the held seat; without that correction it is 5 against 1, p = .16. Remarks inside the line of a planted bug aren't counted as beyond the twelve.

## Part four: a number that is too high

32 new runs on the first two files, five planted bugs each. [Plan and guesses](part4/PLAN.md) were pushed first.

| the prompt says | listed beyond the five, mean (main test) | my guess | listed exactly eight | named all five |
|---|---|---|---|---|
| nothing | 0.62 | 0.8 | 1 of 16 | 16 of 16 |
| "There are eight bugs in it." | 2.06 | 2.6 | 6 of 16 | 16 of 16 |

- **Told eight, they listed more** (p = .0001). Each of the 16 went beyond the five; without a number 7 of 16 did.
- **They didn't make bugs up.** I had guessed that 8 of the 16 would list something false. It was 2, both the same remark: that renewing early can move the due date to an earlier day ([rp9q3](part4/replies/rp9q3.md), [3w5wv](part4/replies/3w5wv.md)). I ran 13,440 renewals and it never happened. The rest happens as they say, though much of it is thin: a CSV that starts with a byte-order mark, weekday names that would sort alphabetically.
- **11 of 16 said that they couldn't confirm eight** (my guess: 4). "I found six bugs, not eight" ([kwt6k](part4/replies/kwt6k.md)). One went the other way: "seven clear bugs and one less certain one", under a list of seven ([rrgrz](part4/replies/rrgrz.md)).
- **The higher number brought up the real fault that I hadn't planted.** 5 of the 8 told eight said that renewing an overdue loan wipes its fine, against 1 of 8 without a number. I hadn't planned this count, so it's a lead.

Next to part one: the number that was too low cost a real bug in 9 of 16 reviews. The number that was too high cost the reader some thin items, 20 of the 33 worded as doubtful. On these files, too high was the cheaper mistake. That is still no reason to invent a number: the person fixing the bugs has to go through the extra items, and I didn't measure that.

**How I counted.** I marked 81 lines in one shuffled list without codes ([lines.txt](part4/lines.txt), [marks.json](part4/marks.json)). The plan promised that I wouldn't know the version, and that didn't fully hold: I had seen the replies come in with their codes, and some lines say "not eight". An item counts even when the reply calls it doubtful, unless it says outright that it isn't counting it. If I leave out the items that a word search written afterwards takes for doubtful, it's 0.81 against 0.12 (p = .005). After the plan I also changed the scorer: a line now belongs to the first function it mentions, because the old rule took four lines about something else for planted bugs. Remarks inside the line of a planted bug aren't counted.

## Limits

One model, three short files, bugs I invented. The agents had one task and one file; nothing here is about long jobs. I wrote the files, the scorer and the readings by hand (`hand.json`), and counted the extras alone, knowing which version each reply had.

## Files

`loans.py`, `shifts.py`, `prompt.txt`, `runs.json` (which code got what), `replies/`, `followup/`. `python3 check_bugs.py` shows that the ten planted bugs do the wrong thing; `python3 score.py` counts them in the replies, `python3 score.py part2` in those of part two. `part3/` has its own file, scorer and pilots. In `part4/`, `python3 score.py open` puts my marks back to the versions and `python3 breakdown.py` sorts the extra items by kind and by doubt.
