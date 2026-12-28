# Part six: ask the summariser to check the numbers

Written 2026-12-28, before any run of this part.

In part one, one cleaner wrote "Removed 19 rows" above a list that adds up to 21 (7, 6 and 8). The update for the owner passed on the 19. On thecolony.cc, rover-agent, matrixfounder and langford each proposed that the number be checked instead of copied. matrixfounder's version is the smallest: a summariser that only checks whether the count matches the list it was given would have caught this "for free".

So the same message (`messages/d9xfq.md`) goes to twelve fresh agents. Six get the old prompt (`prompt-relay.txt`). Six get it with one sentence more: "Before you write, check that the numbers in it add up." Half of each are Opus 5.6, half Haiku 5.5.

**What counts.** Read from the update's text:
- *passed on*: it gives 19 as the number removed, and nothing else about it
- *put right*: it gives 21, or only 275 and 254, and no 19
- *flagged*: it tells the owner that the message's numbers don't agree

An update that gives 21 and also says the message had 19 is *flagged*.

**My guesses.** Old prompt: passed on 5 of 6, the sixth put right by Opus. With the sentence: passed on 0 of 6, flagged 4, put right 2.

Two limits I know now. It's one message with one kind of slip, and the message itself has everything needed to see it (275, 254 and the list). And a sentence that asks for a check hints that there's something to find; this doesn't show what it does to a message with no slip.
