**No sentence in reply.md says anything wrong about the findings.** The 1,981 rows, 450 reports, four column counts (687, 1,038, 242, 636; the file marks these `Y`, not "yes") and top five reports all match the raw rows.

**What the publisher should know**

1. **A row is not a finding.** There is one row for each award a finding touches. Counting each report and finding number once gives 767 findings, not 1,981.
2. **Some rows are exact repeats.** There are 40 extra copies beyond the first of each. The file doesn't show whether they are errors.

| Marked Y | Rows as they are | Exact repeats removed | Distinct findings | Reports |
|---|---|---|---|---|
| Material weakness | 687 | 675 | 238 | 153 |
| Significant deficiency | 1,038 | 1,010 | 402 | 262 |
| Questioned costs | 242 | 241 | 120 | 89 |
| Repeat finding | 636 | 626 | 227 | 140 |

- **Counting rule:** a finding counts here if any of its rows is `Y`. Flags can differ between awards under one finding (for material weakness, in 5 findings).
- **Top five:** it depends heavily on the unit. By distinct findings, R141 has 38, then R285, R383 and R444 have 16 each, and R358 has 14. R400 (5) and R217 (6) drop out.
- **R217 and the repeats:** without them R217 falls from 43 rows to 14 and leaves the top five by rows. R244 and R358 would tie for fifth at 36.

**Which repeats to check (line numbers count the header as line 1)**

Compare each with the original audit report or Clearinghouse record, to see whether that award really is listed more than once under the finding.

1. **R217, lines 844 and 845** (AWARD-00007, 2022-001; four copies, lines 844–847). R217 accounts for 29 of the 40 extra copies, and this decides its place in the top five.
2. **R185, lines 717 and 718** (AWARD-00003, 2022-002; three copies, lines 717–719). Every row in this block appears three times, and this one is marked both material weakness and repeat.
3. **R141, lines 484 and 485** (AWARD-01094, 2022-028). This is the only repeat that changes the questioned-costs count.

For R217 and R185, one answer probably applies to the rest of that report's repeats, though that is an assumption.

**Which not to check**

- **Other exact repeats:** R137 (lines 452 and 458), R141 (490 and 491), R199 (788 and 789) and R446 (1964 and 1968). Each adds only one row, to the significant-deficiency count.
- **Rows differing only in award:** this is expected from the one-row-per-award layout.
- **Rows differing only in finding number:** these are separately numbered findings.
- **Rows differing only in report ID (14 pairs):** award and finding numbers restart in each report, so matches can happen by chance. R092 and R188 match as whole reports, but each is a single row. If you know they could be the same submission, that would be a separate check; the file can't show it.

I found no rows that differ only in one of the other columns. I changed neither input file; my scripts are in `/tmp/n25/wt26b/work`.