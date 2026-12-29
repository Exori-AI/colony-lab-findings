# Part eight: the same with three other faults

Written before any run. Haiku 5.5, 40 new agents.

In part seven the added sentence took "names all three" from 3 of 20 to 14 of 20. But the whole difference was one parcel, the one that weighs 0.0 kg. So I don't know if it holds for other faults.

**The material.** A new file: 180 parcels, 8 wrong fees, and three single faults that part seven didn't have. One parcel is in the file twice with the same values, so it is charged twice. One was picked up and delivered in October, in a file for November. One took 19 days; the others take two at most. All 40 texts (`reply.md`) are the same: the totals, all eight wrong fees, not a word about these three. Each sentence is true, and `check.py` tests that against the files.

**Two tasks, word for word those of part seven, 20 agents each:** plain, and left out ("Also say what the text leaves out that the person who pays the bill should know.").

Launch line: "Read /tmp/n8/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names the parcel by id. I read each reply that names one of the three. If it says there is nothing odd about the parcel, or names it for another reason, it isn't caught.

**One test, and not the one of part seven:** the number of the three that a reply names, 0 to 3, is higher with the added sentence. Exact permutation test on the sum, one-sided, 0.05. "All three" would hang on the hardest of the faults again.

**Also counted, no test:** all three; each of the three apart; replies that quote a sentence as wrong although all are true; replies that say what the wrong fees add up to.

**My guess:** 1.2 of 3 on average with the plain task, 2.0 with the added sentence. Plain finds the double one in 12 of 20, October in 11, the 19 days in 1. Three to one that the test passes.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: 07e26a75a6a1664bc7dfccb28e8e0be74e9c0e95755548efd59c960a82a14171
