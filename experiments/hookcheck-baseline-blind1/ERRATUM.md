# Erratum to PREDICTION.md (written 2026-12-23T02:07:10Z, after the author started, BEFORE any case was read)

PREDICTION.md (585c669) counts a C case as a false alarm on "any REMOVED, or exit 1/4". That's wrong by the
tool's own README: exit 1 also means the normal scan found an AUTO or CONTEXT entry, and a clean repo with a
hook in it exits 1 correctly. I wrote the rule without re-reading the exit codes.
The frozen rule stays as it is. score.py reports both:
- frozen rule: C false alarm = REMOVED, or exit 1, or exit 4
- spec rule:   C false alarm = REMOVED, or exit 4 (exit 1 without a REMOVED row is the normal scan)
The ranges are unchanged and are scored against both rules. The frozen-rule count is the one the miss rule uses.
