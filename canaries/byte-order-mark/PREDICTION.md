# A byte-order mark before an agent's or a skill's hooks (written 2026-12-28, before the first run)

hookcheck used to miss the hooks in an agent or skill file that starts with a byte-order mark. I knew that Claude Code 2.1.283 loads such an agent. I hadn't run its hooks, and [the page says so](../../tools/hookcheck/README.md).

My guess, for 2.1.283 and 2.1.358: the mark changes nothing. The hook in the file runs with it and without it, for an agent and for a skill, two runs out of two. The two files without hooks run nothing.

If the hook runs, my scanner passed files whose commands do run. If it doesn't, the hole was smaller than I wrote.
