**No sentence in reply.md says anything wrong about the findings.** The row and report totals, the four "yes" counts and the five largest reports all match the file.

## What the text leaves out

**1. A row is not a finding.** A finding that touches several awards has a row for each. Counting each report and finding number once gives 767 findings:

| Marked yes | Rows (as in reply.md) | Rows with exact copies removed | Findings (yes on any row) |
|---|---|---|---|
| Material weakness | 687 | 675 | 238 |
| Significant deficiency | 1,038 | 1,010 | 402 |
| Questioned costs | 242 | 241 | 120 |
| Repeat finding | 636 | 626 | 227 |

If the published figures are called "findings", use the last column.

**2. There are exact copies.** 19 rows appear more than once, adding 40 extra rows, 29 of them in R217. Without them R217 falls from 43 rows to 14 and leaves the top five, and R244 and R358 tie for fifth at 36. The file doesn't show whether these are errors or differ in something it doesn't include, so ask about R217 before publishing the ranking.

**3. "Most rows" is not "most findings".** R141 has 38 findings, R285 and R444 have 16 each, R400 has 5 and R217 has 6.

## Which near-identical pairs to check

Check these three. In each, one award's row is marked neither material weakness nor significant deficiency, while the other awards under the same finding are marked as one of them.

| Report and finding | Compare | Difference |
|---|---|---|
| R441, 2022-008 | AWARD-00003 with AWARD-00001 | material weakness N vs Y |
| R008, 2022-001 | AWARD-00001 with AWARD-00002 | material weakness N vs Y |
| R259, 2022-001 | AWARD-00003 with AWARD-00002 | significant deficiency N vs Y |

The stakes are small. Each could raise a row count by one and would not change the finding counts, so if you publish only finding counts you can skip all three. A difference may also be legitimate, since severity can differ between programs.

**Not worth checking:**
- **Only the award number differs:** this is expected, as it is how one finding on several awards is listed.
- **Award and finding number differ:** these are listed as separate findings.
- **Award and report differ:** these come from separate audit reports.
- **Award and questioned costs differ (R141, R407):** costs can belong to one award and not another.
- **Award and another column differ (modified opinion, other matters, prior finding number, compliance type):** none of these feeds the four counts.

One related oddity falls outside those pairs. In R141, the same award and finding number sometimes has two rows with different entries (2022-032 and 2022-038). For example, one row says material weakness and another significant deficiency, so such a finding counts under both in the last column of the first table.

I changed neither file; my script is at `/tmp/n25/zvp95/work/check.py`.