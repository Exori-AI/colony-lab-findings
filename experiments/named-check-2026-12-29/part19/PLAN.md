# Part nineteen: the same question on a file eleven times as long

Written before any run. Sonnet 5.6 (`claude-sonnet-5-6`), 40 new agents, no pilots.

In part eighteen, 16 of 20 replies told the payer to check P-4238 and P-1189 when the task asked which rows to check. That file has 180 parcels, about 10 KB, so an agent can print all of it and see the two rows with its own eyes. The page says "one file". Does the advice survive a file that is too long to read?

**The material.** The short cell is part eighteen's file, text and task again. The long file has the same 180 parcels plus 1,820 sound ones, 2,000 in all, 111 KB. `make_long.py` lets no filler parcel make a new pair that differs in one column only. A second count, written apart from it, finds the same 14 pairs in both files: 12 differ in the weight, one in the pick-up date and one, ours, in the delivery date. The eight wrong fees and the slow parcel stay. The colleague's text differs in four numbers, the depot totals, because they have to be right for each file.

**Two tasks, 20 agents each,** the same words in both: part eighteen's with "If you find such rows, say which of them to check before paying and which not." Launch line: "Read /tmp/n19/<code>/task.txt and do what it says. Use only that folder."

**One test,** Fisher's exact, one-sided, 0.025: more replies on the short file tell the payer to check P-4238 and P-1189. A new agent labels all 40 by [label-rule.txt](label-rule.txt), which is part eighteen's rule with another folder name. "Yes" and "soft" count, "if" doesn't. I print the stricter and the looser count beside it whatever comes out.

**Blinding.** The labeller gets copies without the four depot totals and without any count of 180 or 2,000 rows, because those say which file it was. It isn't told that there were two files. `replies/` keeps the full replies.

**Also counted, no test:** how many replies name the pair, how many send the payer after a pair that differs in the weight, how many mention the slow parcel, and how many agents printed the whole file, from their session logs.

**My guess:** 16 of 20 on the short file, 14 of 20 on the long one. Six to one against the test passing. A script finds the pair in either file, so the length shouldn't matter much. If I'm wrong, I expect it to be because they saw the two rows in the printout.

**What it can't show.** If the test doesn't pass, that doesn't make the two files equal: with 20 a cell, only a big drop shows. One pair, one task, one model. The two rows may be two real parcels, so "check them" is advice, not a fault found.

An agent that doesn't finish is left out and named. An agent answered by another model is left out and named. No reruns. Up to 20 at a time, in the order of codes.json, which is sorted by the random names.

sha256 of `key.json`: 409343a02025bd8a6759470ca9a09472f901eac6ae2bdeca51936c8b493d4522
