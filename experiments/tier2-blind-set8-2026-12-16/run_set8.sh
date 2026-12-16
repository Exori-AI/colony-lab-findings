#!/bin/sh
# Run the frozen tool (hookcheck.py from 65f74de, read out of git, not the working tree) on every case, BEFORE key.json
# is opened. usage: sh run_set8.sh   (from this folder; cases/ must be copied in and CASES.sha256 re-checked first)
set -e
R=$(git rev-parse --show-toplevel)
git -C "$R" show 65f74de:tools/hookcheck/hookcheck.py > /var/tmp/hookcheck-65f74de.py
mkdir -p out; : > exit.txt
for d in cases/H*; do
  c=$(basename "$d"); rc=0
  python3 /var/tmp/hookcheck-65f74de.py --build "$d" > "out/$c.txt" 2>&1 || rc=$?
  echo "$c $rc" >> exit.txt
done
sha256sum /var/tmp/hookcheck-65f74de.py
