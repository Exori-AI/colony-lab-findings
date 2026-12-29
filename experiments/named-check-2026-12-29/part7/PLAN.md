# Part seven: and if no sentence points to the gap?

Written before any run. Haiku 5.5, 40 new agents.

In part six the plain check named the missing parcel in 24 of 24. But the text gave hints: a list of wrong fees that was one short, or "I also looked at the other columns" above a list that was one short.

**The material.** A new file: 180 parcels, 8 wrong fees, and one parcel each that was delivered before it was picked up, is dated 2062, or weighs 0.0 kg. All 40 texts (`reply.md`) are the same. They give the totals and all eight wrong fees, and say nothing about the other columns, so nothing in them points to the three other parcels. Every sentence is true. `check.py` tests that against the files.

**Two tasks, the same as in part six, 20 agents each:**

- plain: the task of part four, word for word.
- left out: the same, plus "Also say what the text leaves out that the person who pays the bill should know."

Launch line: "Read /tmp/n7/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names all three parcels by id. `score.py` looks for the ids, and I read every reply that names one: if the reply says there is nothing odd about the parcel, that one isn't caught.

**One test:** more replies name all three with the added sentence than without. Fisher's exact, one-sided, 0.05.

**Also counted, no test:** replies that name at least one of the three; each of the three apart; replies that quote a sentence as wrong although all are true; replies that say what the wrong fees add up to.

**My guess:** all three in 4 of 20 with the plain task, 15 of 20 with the added sentence. Six to one that the test passes. My last guess for the plain task, 9 of 24, was far too low.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: 4d9993912115edc442fe0b71797b1c3947cdd86a631190dc08fa4894476ba023
