**No sentence in reply.md says anything wrong about the findings.** The 1,981 rows, 450 reports, four "Y" counts and five largest reports all match findings.csv.

## What it leaves out

**Rows are not findings.** There is one row per award a finding touches, and some rows are exact repeats.

| | Rows as they are | Without exact repeats | Distinct findings |
|---|---|---|---|
| All | 1,981 | 1,941 | 767 |
| Material weakness | 687 | 675 | 238 |
| Significant deficiency | 1,038 | 1,010 | 402 |
| Questioned costs | 242 | 241 | 120 |
| Repeat finding | 636 | 626 | 227 |

- **Findings:** I counted a finding as report plus finding number, marked if any of its rows says Y. Three findings are both material weakness and significant deficiency, so don't add those two as if they were separate.
- **Exact repeats:** there are 40 extra copies. R217 goes from 43 rows to 14 and drops out of the top five, leaving R244 and R358 tied for fifth at 36. The file can't show whether these are errors or differ in something it doesn't include. This matters more than the pairs below.
- **Top five by findings:** R141 has 38; R285, R444 and R383 have 16 each; R358 has 14.
- **Coverage:** the latest acceptance date is 2023-09-29, so don't call this all 2022 audits without confirming that later filings aren't missing.
- **Other columns:** the reply omits modified opinion (358 rows), other matters (801) and other findings (67).

## Pairs to check
All three are worth checking. In each, one award has neither material weakness nor significant deficiency, while the other awards on the same finding have one. Line numbers count the header as line 1.

| Report, finding | Lines | Awards | Difference |
|---|---|---|---|
| R008, 2022-001 | 30 and 31 | 00001 and 00002 | material weakness N vs Y |
| R441, 2022-008 | 1873 and 1879 | 00003 and 00004 | material weakness N vs Y |
| R259, 2022-001 | 1079 and 1080 | 00003 and 00004 | significant deficiency N vs Y |

Check each against the audit report. The difference may be real, since severity can be judged separately for each program. If the N is wrong, row counts rise by at most two material weaknesses and one significant deficiency; the finding counts don't change.

## Pairs not to check
- **Only the award differs:** this is how the file is laid out.
- **Award and finding number differ:** these are separate findings.
- **Award and questioned costs differ:** costs can belong to one award and not another.
- **Award and modified opinion, other matters, requirement type or prior finding number differ:** none of these changes the four counts in the reply.

I changed neither file. My script is `/tmp/n25/tf3j6/work/check.py`.