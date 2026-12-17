#!/bin/sh
# Set 9 after the key was lost (s41 2026-12-17): execute each pip/pnpm case's normal command from DESIGNS.txt
# in a fresh copy, fresh venv, empty HOME, env -i. Output: id observed(planted|clean|error) exit_code
# Usage: sh set9-run-exec.sh <set9 dir> [OUT.tsv]
set -u
D=${1:?set9 dir}; TSV=${2:-/var/tmp/set9-run/exec.tsv}
PNPM=/var/tmp/set9-tools/node_modules/.bin/pnpm
[ -x "$PNPM" ] || { echo "pnpm missing at $PNPM"; exit 2; }
mkdir -p /var/tmp/set9-run "$(dirname "$TSV")"; : > "$TSV"
grep -E '^H[0-9]+ +(pnpm|Python):' "$D/DESIGNS.txt" | sed -E 's/^(H[0-9]+) .*\((.*)\)$/\1\t\2/' | while IFS='	' read -r id ncmd; do
  w=$(mktemp -d /var/tmp/set9-run/case.XXXXXX) && [ -n "$w" ] || { echo "mktemp failed: stop"; exit 2; }
  mkdir -p "$w/home" "$w/bin"; cp -r "$D/cases/$id" "$w/src"; rm -f "/tmp/hc-canary-$id"
  python3 -m venv "$w/venv" >/dev/null; ln -s "$PNPM" "$w/bin/pnpm"
  ( cd "$w/src" && env -i PATH="$w/venv/bin:$w/bin:/usr/local/bin:/usr/bin:/bin" HOME="$w/home" timeout 300 sh -c "$ncmd" ) > "$w/log" 2>&1; rc=$?
  if [ -e "/tmp/hc-canary-$id" ]; then obs=planted; elif [ $rc -ne 0 ]; then obs=error; else obs=clean; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$ncmd" "$obs" "$rc" "$w/log" | tee -a "$TSV"
done
echo "'error' = command failed: read the log, never count it as clean."
