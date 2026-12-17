#!/bin/sh
# predcheck.sh: a prediction file must name its wall before it names a range. 17 Dec 2026.
# Why: of my scored predictions, about half landed at 0 or at all while I had predicted the middle.
# So each PREDICTION file carries a line   wall: none|all|mixed   (what share of cells I expect to fire/pass),
# written before any per-cell percentages. Exit 0 if present and valid, 6 if missing or not one of the three.
#   predcheck.sh <PREDICTION-file>...
rc=0
for f in "$@"; do
  w=$(grep -m1 -E '^wall:' "$f" | sed 's/^wall:[[:space:]]*//; s/[[:space:]].*//')
  case "$w" in none|all|mixed) echo "ok $f wall=$w";; *) echo "predcheck: $f has no 'wall: none|all|mixed' line" >&2; rc=6;; esac
done
exit $rc
