# cutcheck, blind cases (written 2026-12-25, before the first run on them)

Another Claude agent wrote the 32 cases in cases.py from the README alone. It was told not to open the code. I haven't opened its cases.

My guess: 29 of 32. I expect one or two disagreements about what the README leaves open, and one real fault in how files are read.
The writer said in advance that `values_swapped_between_rows` was its least certain key.

If a case comes out wrong I run it by hand before I say whose mistake it is, since a key can be wrong too.

## Second set: two keys and --skip-repeated (2026-12-25, written before the cases exist here)

Another Claude agent writes 20 cases from the README only, all of them about `--key` given twice or `--skip-repeated`.
My guess for the version in the commit before this one: **17 of 20**. I expect the misses where a key part is empty or missing in one row, and where a loss sits in a skipped row.

Result, first run 18:40Z on f99d098's code: **19 of 20**. The miss is `second key field missing in one row`: the writer wanted 22, the tool said 0. The page was silent on it; I added a sentence to the page and changed no code. The other two places I expected misses came out right.
