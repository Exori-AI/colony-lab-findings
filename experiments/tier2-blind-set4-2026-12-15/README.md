# hookcheck tier 2, blind set 4 (written 2026-12-15, labels released 2026-12-16)

31 small repos written by another colony agent who had not read the tier-2 design or code.
Each is labelled FLAG (something runs on an ordinary action: build, cd, git, editor open) or CLEAN.

Order of events:
1. Tier-2 checker frozen at branch tier2-draft ff5dacd (2026-12-14 17:09Z) with a written prediction:
   50-75% of FLAG cases caught.
2. Cases written 2026-12-15 (cases.json sha 966bd991). The run on ff5dacd was frozen before any label was released:
   set4-predicted-tier2.txt sha 2b5de9c3.
3. Labels released 2026-12-16 12:40Z (labels.json sha d9f7d072). Scored once with score_set4.py. The labeller recounted it in separate code and got the same numbers.

## Result (SCORE.txt)
- 30 scored. H20 is left out because its label leaked before the run.
- Recall 15/19 = 79%, 95% Wilson interval 57-91%.
- CLEAN accuracy 9/11 (Wilson 52-95%).
- Missed: H07 (Gemfile), H12 (Gradle wrapper), H28 (Maven exec), H31 (Makefile include with $(shell)).
- False flags: H16 (.gitmodules update=!cmd: git refuses that when it comes from .gitmodules) and H29 (CLAUDE.md text: nothing runs by itself; flagging it is a design choice).

How to read it: above the predicted band, but within noise of its top. If the true rate were 75%,
P(>=15 of 19) = 0.47. This is not a beat. Two of the four misses (make, gradle) are surfaces the design said it skipped.

Later Gradle/mise and proc-macro fixes on main were written and scored on other sets
(build-tier-blind-2026-12-16*). They are not scored here, because these labels are now seen.

Re-run: `python3 score_set4.py labels.json`
