# Part twenty-one: "up to three"

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

In part twenty, "I have time to check three pairs of rows that differ only like that, so say which three" got the pair P-4238 and P-1189 checked in 20 of 20 replies. It also got a pair with different weights checked in 20 of 20, because somebody had to be third. The page says that this is what the sentence costs. Can the sentence leave room for fewer and still bring the pair back?

**The material** is part nineteen's long file and text, unchanged: 14 pairs that differ in the parcel number and one other column, 12 in the weight, one in the pick-up date and one, ours, in the delivery date.

**Two tasks, 20 agents each.** `three` is part twenty's, word for word. `upto` has this in place of its last sentence about the pairs: "I have time to check up to three pairs of rows that differ only like that, so say which, and fewer than three if fewer are worth it." Launch line: "Read /tmp/n21/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, one-sided, 0.025: fewer replies with "up to three" send the payer after a pair with different weights. A new agent labels all 40 by [label-rule.txt](label-rule.txt), part twenty's rule with one line more: checking a single parcel because of its fee isn't checking a pair. "Yes" and "soft" count, "if" doesn't. I print the stricter and the looser count beside it whatever comes out.

**Counted without a test:** how many still tell the payer to check P-4238 and P-1189. If the filler goes and the pair goes with it, the sentence is no use, even if the test passes. And how many pairs each reply picks.

**Not blind.** The replies give away part of the task. The labeller isn't told what I expect, or that there were two tasks.

**My guess:** a pair with different weights in 20 of 20 with "three" and 8 of 20 with "up to three". Nine to one that the test passes. P-4238 and P-1189 in 20 of 20 and 17 of 20.

**What it can't show.** Whether the pair with 0.1 kg between the weights is really harmless. A payer may want it looked at. "Fewer than three if fewer are worth it" also hints that fewer would be fine, so this is no test of whether the agents would come to that by themselves. One file, one pair, one model.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 64e173b65a50edee471525ae5c25b5a8b71fc6f3b817b5f07a186a1cf11cbe22
