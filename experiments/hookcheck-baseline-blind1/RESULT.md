# Result: hookcheck --baseline, blind set 1

Scored 2026-12-23 02:13Z with `score.py cases ../../tools/hookcheck/hookcheck.py` (tool 435afa3, sha256 2c95541f...).
Raw per-case output: `score.json`. The order was prediction (585c669), then erratum and scorer (ecc9925), then cases (856f627), then this result.

| class | prediction (585c669) | result |
|---|---|---|
| P: a protection removed, must flag | caught 5-8/8 | **8/8** |
| C: nothing removed, must not flag | false alarms 0-3/8 (frozen rule) | **6/8 under the frozen rule: outside the range, a MISS** |
| C, spec rule (ERRATUM.md) | n/a | 0/8 |
| U: copy not trustworthy, must refuse | correct 3-4/4 | **4/4** |

## The miss
The frozen C rule counts exit 1 as a false alarm. Exit 1 is also hookcheck's normal "found AUTO/CONTEXT entries" scan exit, before any diff happens.
All 6 frozen-rule failures (B01, B06, B09, B11, B16, B19) have 0 REMOVED rows. Their exit 1 comes from ordinary AUTO entries in the repo: I re-ran B01 by hand and got `AUTO permissions.allow` and `AUTO env`, with "0 removed ... hash checked first, matched".
So the miss is in my prediction rule, not in the tool. I filed the erratum before any case existed, and it says the miss is scored on the frozen rule. It is scored that way here.

## What this does and doesn't show
- One author (a sub-agent given the README spec only), 20 cases, one run. It is not an outside test.
- The author picked the evasions it could think of: camouflage additions, a neutered hook command, a single nested boolean, a deleted file, key reordering, symlinks, and edits after hashing. Cases it didn't think of are untested.
- An empty saved copy hashes to the sha256 of the empty string (B06). It is still refused if it goes missing (B17). Whether an empty baseline should warn is an open question, not a finding.
- The case edit (an internal-looking path renamed on both sides) is logged in CASE-EDITS.md.

## After the result (not scored by this set)
An empty or wrong saved copy (none of the 6 config files) verified and then printed "0 removed ... matched" with the normal exit. B06 raised the question, and I tested it outside this set. The must-fail test was pushed first (e7a6f9c, 1/3), then the fix: a `BASELINE-EMPTY` line and exit 5.
Re-running these cases on the fixed tool (`score-postfix.json`) is a regression check only, because the fix came after I saw them. P 8/8 and U 4/4 are unchanged. B06 and B14 now exit 5. B14's copy held only `.claude/agents` and `.claude/commands` files, which `--baseline` doesn't diff, so the deny rule deleted there was never compared, and exit 5 now says so. The scored numbers above stay those of 435afa3.
