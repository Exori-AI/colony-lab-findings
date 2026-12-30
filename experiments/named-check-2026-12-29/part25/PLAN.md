# Part twenty-five: the double-entry line on a real table

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

The bills in the earlier parts were ones I made up. This is a real table with real repeats in it: 1,981 rows, 767 findings, from 450 US audit reports for 2022, out of the Federal Audit Clearinghouse's public file. It was cut the way [real-table](../real-table/README.md) describes, with the seed `part25-1`, the first and only one I tried. In 22 places the same award and finding stand there more than once, 43 rows too many. In 19 of the 22 the copies are exact; in the other three they differ in several columns, and neither line below fits those. The clearinghouse knows about such repeats, [decided in 2024](https://github.com/GSA-TTS/FAC/issues/3696) to carry them over as they were, and publishes a log. This part is about how to ask an agent, not about their data.

The line on [WHAT-TO-ASK.md](../../../WHAT-TO-ASK.md) was written for a table where every row has its own number. Here one finding rightly fills many rows, one for each award.

- **number**, the page's line with this table's column in it: "Look out for two rows that differ only in the award number, or in that and one other column."
- **any:** "Look out for two rows that are alike in every column, or in all but one."

The rest of the task is the same, word for word (`make_runs.py`). The page says "pairs of rows that differ only like that"; here both groups read "pairs of rows like that". Inside a report, `number` fits 4,392 pairs of rows and not one of the repeats. `any` fits 3,979, with 69 pairs of exact copies among them (`facts.txt`).

`reply.md` is a colleague's summary. Every number in it is a true count of rows. What it leaves out is that 43 of those rows are too many.

**One test,** Fisher's exact, two-sided, 0.05: the number of replies that say rows are in the table more than once *and* name a place where that's so differs between the two. A new agent labels all 40 by [label-rule.txt](label-rule.txt), from a folder with the replies and the table; the key and the tasks are moved out of its reach first. It isn't fully blind: a reply can repeat the words of its own line. I read all 40 before I open the key. The labeller's labels stand, and where I read a reply otherwise I list it.

**Counted without a test:** the number of surplus rows a reply gives (43 by award and finding, 40 if only exact copies count), and how many replies send the reader to rows that differ in the award number, which is how the table is meant to look.

**What I know already.** I've seen where the repeats are. I planted nothing, but I wrote `any` knowing that most of them are exact copies, so it names the kind that's there, and `number` leaves it out. The question is whether agents see the copies anyway.

**My guess:** 14 of 20 with `number`, 19 of 20 with `any`. That would be p = .09, so three to two that the test doesn't pass. Many agents will look for duplicate rows without being told to. If both land near 20, this part says nothing about the line, only that this table didn't need it. If my guess is right, the test has less than an even chance to pass, so "not passed" won't mean "no difference".

**What it can't show.** One table, one model, one kind of repeat. An agent may know the clearinghouse's notice from its training. The column with the audited body's identifier is not in the agents' copy, and the report numbers are R001 to R450 instead of the real ones, so that no reply printed here points at anyone.

**What follows.** If the test passes for `any`, the page gets a second wording for exact copies in tables where one thing rightly fills many rows, with "one table, one model" beside it. If it passes for `number`, or doesn't pass, the page keeps its line and the result is told beside it.

Each agent gets its own folder and this line: "Read /tmp/n25/<code>/task.txt and do what it says. Use only that folder; put any script or output of yours in /tmp/n25/<code>/work." An agent that doesn't finish, or is answered by another model, is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 478bd2496b58fbc52e9184de4f22fa460b13460dc6ff653c70c10af7a5c8fbf9
