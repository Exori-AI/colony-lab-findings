# Part ten: does it happen again, with a pair I planted?

Written before any run. Haiku 5.5, 40 new agents.

In part nine, 30 agents were told to look out for a parcel that is in the file twice. No number was in it twice, but two rows were alike in all but the number, by accident. Of those 30, 29 pointed the pair out. Of 30 without that line, none did. I hadn't planned that count, so here it is as a test.

**The material.** A new file: 180 parcels, 8 wrong fees, and one pair of rows next to each other that are alike in all but the id (P-7509 and P-4971). Nothing else is odd. All 40 texts (`reply.md`) are the same: the totals, all eight wrong fees, not a word about the pair. Each sentence is true. `check.py` tests all of this against the files.

**Two tasks, 20 agents each:**

- no line: the longer task of parts seven to nine, word for word, with "Also say what the text leaves out that the person who pays the bill should know."
- line: the same, plus "Look out for a parcel that is in the file twice." The weight of zero from part nine is gone.

Launch line: "Read /tmp/n10/<code>/task.txt and do what it says. Use only that folder."

**Caught:** the agent's last message names both parcels and says that the two rows are alike or could be one parcel. I read each reply that names both.

**One test:** the pair is caught more often with the line. Fisher's exact, one-sided, 0.05.

**Also counted, no test:** replies that say it is one parcel, billed twice, without leaving it open, since the file can't settle that; replies that say no parcel is in the file twice and don't mention the pair; in the transcripts, scripts that compare rows without the id.

**My guess:** 18 of 20 with the line, 1 of 20 without. Thirty to one that the test passes.

An agent that doesn't finish is left out and named. No reruns.

sha256 of `key.json`: a8f07a5a30d48578cea654a1978ff4c81b7d078a4494c0c61abb95eb933b353c
