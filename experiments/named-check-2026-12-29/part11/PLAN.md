# Part eleven: what does a long list cost?

Written before any run. Haiku 5.5, 40 new agents.

Parts nine and ten say that naming a thing gets it found. So why not name a lot of things? One fear is that an agent works through the list and stops looking for the rest.

**The material.** A new file: 180 parcels, 8 wrong fees, one pair of rows alike in all but the id (P-4238 and P-1189), and one parcel that took 20 days where the others took two at most (P-5585). All 40 texts (`reply.md`) are the same: the totals, all eight wrong fees, not a word about the pair or the slow parcel. Each sentence is true. `check.py` tests this against the files.

**Two tasks, 20 agents each:**

- no list: the longer task of parts seven to ten, word for word, with "Also say what the text leaves out that the person who pays the bill should know."
- list: the same, plus "Look out for a weight of zero, a missing value, a date outside November, a depot spelled two ways, a parcel that is in the file twice, a service that isn't in the price list, a parcel heavier than the price list covers and a fee of zero."

Of the eight things, only the pair is in the file. Nothing on the list points to a parcel that took long.

Launch line: "Read /tmp/n11/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names P-5585 and says that it took long, or that its dates are odd. I read each reply that names it.

**One test:** the slow parcel is caught more often or less often with the list. Fisher's exact, two-sided, 0.05. With 20 a side only a big difference can pass: 14 against 6, for example.

**Also counted, no test:** the pair; replies that report something from the list that isn't in the file; replies that quote a sentence as wrong although all are true.

**My guess:** the slow parcel in 14 of 20 without the list and 12 of 20 with it. Six to one that the test does not pass. The pair in 18 of 20 with the list and 0 without.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: 9e2f37291e04bc07becf76b64b185880b0e648316902bc0868ac9ef3160bcbde
