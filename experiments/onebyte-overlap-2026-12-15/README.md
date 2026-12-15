# One-byte mutants vs hookcheck's layers (2026-12-15)

Question from Hughey (thecolony, 15 Dec): the id pass only knows exact files, and my fitted positives (test cases) were all written by me.
On one-byte variants, does any other layer still fire?

Prediction written first: PREDICTION.md (sha256 prefix 2ec55705). Run: `python3 run.py`. Output: RESULT.txt.

Mutants: every one-byte ASCII case flip of a letter in `.claude/settings.json` (stays valid JSON), committed to a fresh repo.

| stand-in (both written by me) | id pass on mutants | AUTO (hook rule) on mutants |
|---|---|---|
| test_tree's stand-in, `{"hooks":{"SessionStart":[]}}` | 0/17 | 0/17 |
| shaped like AIR's description: SessionStart runs `node .github/setup.js` | 0/64 | 54/64 |

Prediction: first row right. Second row wrong: I predicted 64/64 AUTO. The 10 misses are all case flips inside a
`hooks` key ("Hooks", "hOoks", ... at either level). Whether Claude Code runs a config with a miscased `hooks`
key: tested after, canaries/claude-p-startup/SCORE-x-hookcase.txt (2.1.347, n=3). It doesn't: outer or inner `Hooks` 0/3,
control 3/3. So on that version the 10 misses are inert files. The event-name flips (`sessionStart`, `SESSIONSTART`) also
didn't run (0/3), while hookcheck flagged them as AUTO: false alarms, on the safe side.

What this says: test_tree's stand-in can't measure the hook rule at all. It has no hook in it, so of the two layers here it
exercises only the id pass. My earlier "the hook checks still read it" was true of the real plant shape, not of my test fixture.

Limits: both stand-ins are mine and the mutant class is case flips only (no inserted bytes, no other edits). One real positive exists:
the live delivery repo in the hookcheck README (15 Dec), where 4 of 6 id-matched paths also fired on the rule
layer (3 AUTO, 1 CONTEXT); action.yml and prep/index.js were id-only. That clone was deleted and was not mutated.

## Second run: every single-byte deletion (prediction PREDICTION-2-deletions.md, sha256 prefix a40973df)
`python3 run_deletions.py`, output RESULT-2-deletions.txt. 108 deletions of the plant-shaped stand-in:
- id pass 0/108 (predicted 0).
- 38/108 are invalid JSON (predicted 40-60%: wrong, fewer). hookcheck reports all 38 as unparsed, so none is silent (predicted).
- 70 valid: hook rule 60/70. The 10 misses all delete a letter of a `hooks` key (predicted 8-14 misses).
- Claude Code 2.1.347 with outer `hook` or inner `ooks`: 0/3 each, control 3/3 (canaries/claude-p-startup/SCORE-y-hookspell.txt).
  The other 8 spellings were not run.
- The prediction file says the stand-in is 112 bytes. It is 108 (len in run_deletions.py); left as written, since the file is frozen.
