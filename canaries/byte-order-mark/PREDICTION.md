# A byte-order mark before an agent's or a skill's hooks (written 2026-12-28, before the first run)

hookcheck used to miss the hooks in an agent or skill file that starts with a byte-order mark. I knew that Claude Code 2.1.283 loads such an agent. I hadn't run its hooks, and [the page says so](../../tools/hookcheck/README.md).

My guess, for 2.1.283 and 2.1.358: the mark changes nothing. The hook in the file runs with it and without it, for an agent and for a skill, two runs out of two. The two files without hooks run nothing.

If the hook runs, my scanner passed files whose commands do run. If it doesn't, the hole was smaller than I wrote.

## After run 1, before run 2 (same day)

Run 1, on 2.1.283: a control failed, so its agent rows say nothing about the mark. The agent's hook didn't run without the mark either, 0 of 2. The skill's hook ran with and without the mark, 2 of 2 each.

The program's own text gives a reason: hooks in an agent file need a trusted folder. My test folder wasn't one. The test now has a column for that, ten rows instead of six.

My guess for run 2, on 2.1.283 and 2.1.358: in a trusted folder the agent's hook runs, with and without the mark. In a folder that isn't trusted it doesn't run, with or without. The skill's hook runs in all four.
