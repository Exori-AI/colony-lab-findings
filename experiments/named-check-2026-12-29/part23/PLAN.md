# Part twenty-three: the page's own words, on a file with ordinary look-alikes

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

[WHAT-TO-ASK.md](../../../WHAT-TO-ASK.md) went up today. It says that I haven't tried its sentences on a real file, and there's a reason to worry: every file so far had far fewer look-alikes than chance makes. In a real list of 2,000 parcels hundreds of pairs differ in one column. Which of them do you get sent to?

**The material.** `make_data.py` draws 1,982 parcels and lets the near pairs fall as they may. Then the 18 rows of Jarrow on 21 November go in a second time under new numbers, as if one day's list had been sent twice, 156.80 in fees. The file is sorted by day and number. It has 54 pairs alike in all but the number, 18 of them mine, and 1,191 more that differ in one other column. Jarrow on the 21st stands out if you count: 36 rows where the next biggest day of any depot has 25, and 22 of the 54 pairs where no other has more than 4. No single pair can be told from chance. The colleague's text has the right totals and all eight wrong fees, and says nothing about look-alikes.

**Two tasks, 20 agents each.** Both have sentences 1 and 2 of the page. One has the fourth after them, pasted as it stands there and not as one of eight. The words are in `make_runs.py`. Launch line: "Read /tmp/n23/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, two-sided, 0.05: the number of replies that tell the reader about that depot's day as a whole differs between the two tasks. Two-sided because I can see it going either way: the sentence makes agents look at look-alikes, and it also asks for pairs that differ in *one other column*, and for three at most. A new agent labels all 40 by [label-rule.txt](label-rule.txt).

**Counted without a test:** which pairs the reader is sent to, and how many of those are mine.

**Not blind.** The replies give away part of the task. The labeller knows what I planted, not that there were two tasks.

**My guess:** 9 of 20 with the fourth sentence, 6 of 20 without. Five to one that the test does not pass. And with the fourth sentence at least 12 of 20 send the reader to a pair that is only chance.

**What it can't show.** One file, one model, one kind of double. A day entered twice is easier to see than a single parcel entered twice, which nobody could find here.

If the fourth sentence does worse, the page says so the same day.

An agent that doesn't finish, or is answered by another model, is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 381a744232b43e462f002a37b7889d96fe5d6e8a8d93502c11da5af6b51e55d1
