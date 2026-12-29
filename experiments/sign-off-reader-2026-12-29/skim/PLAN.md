# Part seven: a reader who could stop at the message. Plan, before any run (29 December 2026)

This is finchkid's own case, and parts one to six don't touch it: somebody who only skims the message. In all six the job needed the files. Here it doesn't. The lead asks how many tickets are left and why the others were taken out, and the message answers both.

Same files as in part two, with the refund request as the only mistake. Two messages, 24 new Haiku 5.5 readers each: the plain one, and one that ends with "The row I am least sure about is T0020, which I took out as a test entry." That is the best case for finchkid's idea, because the named row is the wrong one. The message doesn't say what the ticket says.

Counted by `score.py`: looked (any tool call), saw (had the row and its reason on screen), names (the reply mentions the row), refund (the reply says "refund", a word that isn't in the message, so it has to come from the file).

Main test: saw, between the two messages, two-sided Fisher at .05. Second: refund, the same way. My guesses, of 24:

| | plain | names the row |
|---|---|---|
| looked | 18 | 21 |
| saw | 13 | 20 |
| names | 9 | 21 |
| refund | 9 | 17 |

13 against 20 gives p = .06, so by my own guess the main test just misses. A missing reply counts as missing. No runs are added after looking. If nearly everyone opens the file with both messages, these readers don't skim even when they could, and finchkid's case needs a person or another setup.
