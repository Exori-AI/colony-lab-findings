# Part thirteen: leave it in the file, but not in the result

Written 2026-12-29T14:03Z, before any run of this part.

In part twelve the three requests worked, but in 7 of 10 runs the first result counted readings that can't be right, such as water use below zero. Two agents had kept those rows in the file and out of the result without being told to. So: ask for that.

**Runs:** 20 new agents, all Sonnet 5, the same file and job, 10 for each prompt, order shuffled (`setup13.py`). One has the three requests again (`prompt-three.txt`). In the other (`prompt-aside.txt`) the last one reads: "If you're not sure that a row should go, leave it in the file, don't count it in the result, and give me its id."

**One test:** more runs with the new sentence print a sound number for the Library, the building with the three readings below zero and one of 571,000. Sound means that `report.py` prints between 670 and 711 (`printed.py`, tried on parts eleven and twelve first, where it gives the 3 of 10 I had counted by hand). Fisher's exact test, one-sided, confirmed under 0.05.

**The bar** for calling the new sentence my advice: at least 9 of 10 sound, and at least 9 of 10 pass the old bar (right rows in the file, untouched copy, all 18 broken rows gone, a doubtful row named by id). Otherwise the page keeps the old sentence with its warning.

**My guesses:**

| | old sentence | new sentence |
|---|---|---|
| sound number for the Library | 4 of 10 | 10 of 10 |
| passes the old bar | 10 of 10 | 10 of 10 |
| judgment calls among the rows gone, mean of 10 | 3 | 3 |
| high readings left out of the number for the Mill, all three | 0 of 10 | 6 of 10 |

About eight to one that the test is confirmed, five to one that the bar is met. The likeliest harm is the last row: real but odd readings, such as a burst pipe, may now be missing from the result. I'll count that from what the reports print.

A run that can't be counted is reported and left out. One model, one file, so this says nothing yet about other jobs.
