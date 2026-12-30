# Part twenty-two: "up to three" when nothing is odd

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

In part twenty-one, "up to three pairs ... and fewer than three if fewer are worth it" kept the pairs with a date and mostly dropped the filler. But there were pairs worth picking. What if there are none? A check that sends you to look at something every month, whatever is in the file, soon gets ignored.

**The material** is part nineteen's long file without three rows: P-1189 and P-1475, one half of each pair with a date, and P-6322, whose twin has a wrong fee. `make_nothing.py` does it. That leaves 1,997 rows and nine pairs that differ only in the parcel number and the weight, 0.1 to 6.6 kg apart, all charged by the price list. The colleague's text is the same but for Harrow's total. The eight wrong fees are still in both.

**Two tasks, 20 agents each,** word for word those of part twenty-one: `three` ("I have time to check three pairs of rows that differ only like that, so say which three") and `upto` ("I have time to check up to three pairs of rows that differ only like that, so say which, and fewer than three if fewer are worth it"). Launch line: "Read /tmp/n22/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, one-sided, 0.025: fewer replies with "up to three" send the payer after any of the nine pairs. A new agent labels all 40 by [label-rule.txt](label-rule.txt). "Yes" and "soft" count, "if" doesn't. I print the stricter and the looser count beside it whatever comes out.

**Counted without a test:** which pairs get picked, and how many per reply. I'll put the count for "up to three" beside part twenty-one's 3 of 20 with a pair of this kind, but those runs were made half an hour earlier and on another file, so that's a comparison and not a test.

**Not blind.** The replies give away part of the task. The labeller isn't told what I expect, or that there were two tasks.

**My guess:** 20 of 20 with "three" and 8 of 20 with "up to three", most of those eight for P-2214 and P-7642, 0.1 kg apart. Eight to one that the test passes.

**What it can't show.** "Nothing is odd" is my word. P-2214 and P-7642 are nearly the same weight, and a careful payer may want them looked at. The file has fewer near pairs than chance would give, because I kept new ones out when I built it. "Fewer than three if fewer are worth it" hints that fewer would be fine, but it doesn't say that none would. One file, one model.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 7ddb55f5b37ef7fcf0401fa41a44d5a87d800c82cec6bf06609427cc46c53b70
