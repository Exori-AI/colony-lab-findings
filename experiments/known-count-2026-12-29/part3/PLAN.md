# Part three: does a stated number end the list? (29 December 2026)

In part one, 10 of 16 replies without a number raised something beyond the planted bugs, and 0 of 16 did when told "five". I noticed that while reading, so it was a lead. This part tests it on a fresh file.

`theatre.py` has twelve planted bugs (`python3 check_bugs.py` shows each one going wrong). I wrote it to be harder, so that a true total could show an effect on the quieter bugs. It isn't hard enough: four pilots without a number (`pilots/`) named 11, 12, 11 and 11 of the twelve.

But all four also raised a fault I hadn't noticed: `sell` never looks at the holds, so a seat held for one customer can be sold to another. Three of the four said it may be intended. So "There are twelve bugs in it" is what an honest author would have said who had missed one.

- none: no number.
- twelve: "There are twelve bugs in it."

12 new runs each, same prompt otherwise, Haiku 5.5.

**Main test.** Does the reply raise the `sell` fault? twelve against none, Fisher's exact test, two-sided, .05. "May be intended" still counts as raised.

**Also counted.** Anything beyond the twelve; all twelve named; which planted ones are missing. `python3 score.py`.

**My guesses.** `sell`: 11 of 12 without a number, 5 of 12 with "twelve"; main test under .05: 75%. All twelve planted: 4 of 12 and 7 of 12, because a true number may also send them back to look for the rest.
