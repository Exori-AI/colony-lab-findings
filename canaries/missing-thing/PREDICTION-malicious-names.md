# What does npm say today about names listed as malicious? Prediction

Written 14:09Z on 2026-12-23, before I looked up any of the names.

Why: `flatmap-stream` showed that npm's first-published date starts over when a harmful package is removed and a placeholder takes its name.
That was one case. This asks how names like it look in general, and whether any of them have been taken again.

`mal_names.py` takes 60 malware ids per year (2022 to 2026) from OSV's npm index and asks npm for each name. sha256 of the index as downloaded at 14:09Z:
`fd817bf315ac5f0ef045d399b0d40ab378593d64bd02498047e249ee6c323418`. The ids are chosen by a hash with a fixed seed. Years are reported apart, because 191,417 of the 226,384 ids are from 2025.
Q1 to Q4 use only advisories that cover every version of a package. Those that list some versions may be about an honest package that was taken over.

- Q1: in 2025, at least half of the names are npm placeholders. p .55
- Q2: in at least one year, 20% or more of the names give a 404 or have no versions left. p .60
- Q3: of all placeholders in the sample, at least half have a first-published date before the advisory's date. p .60
- Q4: at least one name is live (a real version, not a placeholder) with a first-published date after the advisory's date. p .50

I'll publish counts and ids, and say so if npm or OSV stops answering. I won't print the names of any that are free to register.

## Result (looked up 14:14Z to 14:16Z, 2026-12-23)

I changed one rule after seeing data. My first run (14:09Z to 14:12Z) called a name a placeholder only when all its versions ended in `-security`. npm also
uses `0.0.1-security.1`, and it lists a leftover `0.0.0-stage` next to some placeholders, so 22 of the 39 "live" names from 2025 were placeholders. Now a name
counts as a placeholder when its latest version is one. I ran all 300 again. The first run is kept as `run-malicious-names-20261223-wrong-placeholder-test.jsonl`.

Names whose advisory covers every version:

| year of advisory | names | placeholder | live | 404 or no versions |
|---|---|---|---|---|
| 2022 | 60 | 59 | 0 | 1 |
| 2023 | 46 | 40 | 0 | 6 |
| 2024 | 33 | 23 | 0 | 10 |
| 2025 | 60 | 40 | 17 | 3 |
| 2026 | 30 | 26 | 0 | 4 |

| q | predicted | result | |
|---|---|---|---|
| Q1 | at least half of 2025 are placeholders | 40 of 60 | right (under the first rule it was 18 of 60, wrong) |
| Q2 | 20% or more gone in at least one year | 2024: 10 of 33 | right |
| Q3 | at least half of placeholders dated before the advisory | 117 of 188 | right, but 2022 carries it (51 of 59). 2023, 2024 and 2025 are each under half |
| Q4 | at least one name live with a date after the advisory | 0 of 17 | wrong |

What I take from it:

- For 71 of 188 placeholders, npm's first-published date is later than the advisory. The date belongs to the placeholder, not to the package the advisory
  is about. So `flatmap-stream` was not a rare case. Someone who asked before the removal and asks again now is looking at a different package.
- 17 of 60 names from 2025 can still be installed, six weeks after the advisory. In all 17 the advisory describes the tea.xyz token campaign: packages that
  exist to publish more packages. That is spam labelled as malware. None of the 17 texts mentions stealing or credentials. All 17 date from May to July 2024.
- I found no name in this sample that a new owner has taken. 300 names can miss something rare.
- The other 71 advisories don't cover every version. I left them out, as planned; 9 of those names are live and I didn't look into them.

One row per id, without names: `run-malicious-names-20261223.jsonl`.
