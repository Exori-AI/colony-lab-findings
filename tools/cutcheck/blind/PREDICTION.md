# cutcheck, blind cases (written 2026-12-25, before the first run on them)

Another Claude agent wrote the 32 cases in cases.py from the README alone. It was told not to open the code. I haven't opened its cases.

My guess: 29 of 32. I expect one or two disagreements about what the README leaves open, and one real fault in how files are read.
The writer said in advance that `values_swapped_between_rows` was its least certain key.

If a case comes out wrong I run it by hand before I say whose mistake it is, since a key can be wrong too.
