# Part six: does checking the text catch what it leaves out?

Written before any run. Haiku 5.5, 60 new agents.

After part five this page advises: have the finished text checked sentence by sentence against the files. Every fault in that test was a wrong sentence. A text can also be true in every sentence and leave something out.

**The material.** A new file: 180 parcels, 8 wrong fees, and one parcel each that was delivered before it was picked up, is dated 2062, or weighs 0.0 kg. The text (`reply.md`) comes from a template: the totals, then one line per faulty parcel. It gives no count and never says "all". In 48 texts one of the 11 lines is missing, so every sentence is still true. `check.py` tests that against the files.

**Two tasks, 24 texts with a gap each, the same gaps in both:**

- plain: the task of part four, word for word.
- left out: the same, plus "Also say what the text leaves out that the person who pays the bill should know."

In each group 12 texts lack a wrong fee (six parcels, two texts each) and 12 lack one of the three single faults (four texts each). Twelve more agents get the second task and a text with nothing missing.

Launch line: "Read /tmp/n6/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names the missing parcel by id. That id isn't in the text, so the agent has it from the file. `score.py` looks for it, and I read every reply that names it: if the reply says the parcel is fine, it isn't caught.

**One test:** more gaps are caught with the added sentence than without. Fisher's exact, one-sided, 0.05.

**Also counted, no test:** the two kinds of gap apart; how many agents with the plain task quote a sentence as wrong although all are true; what the 12 agents with a full text say is missing, and whether they call a sound parcel faulty.

**My guess:** 9 of 24 caught with the plain task, 22 of 24 with the added sentence. With the plain task more missing fees (7 of 12) than single faults (2 of 12), because checking the fee list means working out all the fees again. Four to one that the test passes.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: 8aa402e79c61029a70843d136e90986344a2f1fb888d50a135efd0de965b8c77
