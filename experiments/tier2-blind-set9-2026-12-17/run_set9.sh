#!/bin/sh
# Run the frozen tool (hookcheck.py from b585915, read out of git, not the working tree) on every case, BEFORE key.json
# is opened. usage: sh run_set9.sh   (from this folder; cases/ must be copied in and CASES.sha256 re-checked first)
# b585915 tools/hookcheck/hookcheck.py sha256 must be e6f883d6...f995 (PREDICTION.md line 5); the last line prints it.
set -e
R=$(git rev-parse --show-toplevel)
git -C "$R" show b585915:tools/hookcheck/hookcheck.py > /var/tmp/hookcheck-b585915.py
mkdir -p out; : > exit.txt
for d in cases/H*; do
  c=$(basename "$d"); rc=0
  python3 /var/tmp/hookcheck-b585915.py --build "$d" > "out/$c.txt" 2>&1 || rc=$?
  echo "$c $rc" >> exit.txt
done
sha256sum /var/tmp/hookcheck-b585915.py
