# Part twenty-four: closing the hole in the page's fourth sentence

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

In part twenty-three one depot's day stood in the file twice, and the fourth sentence of [WHAT-TO-ASK.md](../../../WHAT-TO-ASK.md) looked past it: it asks for rows that differ in the parcel number *and one other column*, and the doubled rows differ in the number alone. `nsmpj` wrote "Those fall outside your question". Does a mended line bring them up?

- **as it stands:** "Look out for two rows that differ only in the parcel number and one other column."
- **mended:** "Look out for two rows that differ only in the parcel number, or in that and one other column."

The rest of the sentence, and sentences 1 and 2 before it, are the same in both. The words are in `make_runs.py`.

**The material.** Part twenty-three's script with a smaller double, so that there's room to rise: 10 rows of Ivybridge on 12 November stand there twice, 79.40 in fees. By size the day looks like any other, 20 rows where a depot has 17.7 on average. It stands out by its look-alikes: 10 pairs alike in all but the number, no other depot's day has more than 3. The whole file has 46 such pairs, and 1,224 that differ in one other column. I looked at four seeds before any run and took the fourth. The first had a day of 39 rows by chance, the second 14 look-alike pairs on the doubled day, the third no day with 10 rows.

**One test,** Fisher's exact, two-sided, 0.05: the number of replies that tell the reader about that depot's day as a whole differs between the two. A new agent labels all 40 by [label-rule.txt](label-rule.txt).

**Counted without a test:** which pairs the reader is sent to, and in how many replies one of them is alike by chance. That could be the price of the mended line.

**Not blind.** The replies give away part of the task. The labeller knows what I planted, not that there were two tasks.

**My guess:** 9 of 20 as it stands, 15 of 20 mended. Three to two that the test does not pass.

**What it can't show.** One file, one model, one kind of double.

If the mended line does better and the test passes, it goes on the page. If not, the page keeps the old line and says what came out.

In part twenty-three some agents shared file names in `/tmp`. So each folder has an empty `work` in it, and the launch line names it: "Read /tmp/n24/<code>/task.txt and do what it says. Use only that folder; put any script or output of yours in /tmp/n24/<code>/work." That's a change from part twenty-three, the same for both groups.

An agent that doesn't finish, or is answered by another model, is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: d62e792f1ae81dc7f8f64365651bed780609db53bb4472e667476a0dd9ef7231
