**No sentence in reply.md says anything wrong about the findings.** The 1,981 rows, the 450 reports, the four "yes" counts and the five largest reports with their row counts all match findings.csv. The counts also agree with "counted the rows as they are".

## What the publisher should know

**Rows are not findings.** There is one row per award a finding touches. The 1,981 rows come to 767 findings, counted as distinct report and reference number:

| Mark | Rows | Findings (any row "yes") |
|---|---|---|
| Material weakness | 687 | 238 |
| Significant deficiency | 1,038 | 402 |
| Questioned costs | 242 | 120 |
| Repeat finding | 636 | 227 |

- In 20 findings the yes/no marks differ between rows, so the "any row" rule should be stated.
- By findings, the largest reports are R141 (38), then R285, R383 and R444 (16 each), then R358 (14). R400 and R217 drop out.

**Some rows are exact copies.** There are 19 sets of rows alike in every column, with 40 rows beyond the first of each. The file can't show whether these are real duplicates or entries that differ in something it doesn't include. If all the extra copies were removed:

- Material weakness would be 675, significant deficiency 1,010, questioned costs 241 and repeat finding 626.
- R217 would fall from 43 rows to 14 and leave the top five. R244 and R358 would tie for fifth at 36.
- The finding counts above would not change.

## Which pairs to check

Check two, against the source reports. Line numbers count the header as line 1.

1. **R217, lines 852 and 853** (award 00009, finding 2022-002, material weakness). The file has this row four times. R217 accounts for 29 of the 40 extra rows and decides the top five.
2. **R185, lines 717 and 718** (award 00003, finding 2022-002, material weakness and repeat). The file has this row three times, and awards 00001 and 00002 are tripled too. R185 accounts for 6 extra rows.

Together these two reports cover all of the possible change in material weakness and repeat findings, and 23 of the 28 in significant deficiency. One pair won't prove the other sets in the same report have the same cause, but it is a reasonable guide.

**A third check isn't worth it.** The other sets are single extra copies in R137 (lines 452 and 458), R141 (484 and 485, 490 and 491), R199 (788 and 789) and R446 (1964 and 1968). Together they are 5 rows: 5 significant deficiency, 1 of them also questioned costs.

**Rows alike in all but one column don't need checking.**
- **Only the award differs:** this is how the file is built, one row per award.
- **Only the reference number differs:** these are separately numbered findings.
- **Only the report ID differs (14 pairs):** these are different reports with the same values. That includes R092 and R188, which are one row each and identical apart from the ID.
- **Only a yes/no mark or another column differs:** there are no such rows.

I changed neither file; my scripts are in /tmp/n25/nm55c/work.