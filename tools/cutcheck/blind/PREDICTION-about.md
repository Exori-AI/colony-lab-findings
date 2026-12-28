# cutwatch --about, blind cases (written 2026-12-28, before the cases exist)

Another Claude agent gets the README and nothing else, and writes 16 cases: which sessions run, what happens to the files in each, then which file is asked about, with the exit code and what the answer must and must not contain.

My guess, before any fix: 12 of 16 come out as the writer expects. I expect the misses in losses that aren't rows (a missing column, missing words, an emptied file), where the page doesn't say what `--about` prints, and in a file that was deleted and came back.
