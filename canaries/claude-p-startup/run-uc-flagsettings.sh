#!/bin/sh
# Run uc: does disableAllHooks in USER settings stop hooks that come only from --settings '<json>'?
# Predictions: PREDICTION-uc-flagsettings.txt (b2e5ce6). usage: CLAUDE=/path/to/claude sh run-uc-flagsettings.sh [N]
set -u
CLAUDE=${CLAUDE:-claude}
N=${1:-2}
V=$($CLAUDE --version 2>/dev/null | head -1 | cut -d' ' -f1)
for c in D0 D1 D2; do
  i=0; hit=0
  while [ $i -lt "$N" ]; do
    H=$(mktemp -d -p /var/tmp); d=$(mktemp -d -p /var/tmp); git -C "$d" init -q; mkdir -p "$H/.claude"
    [ $c = D0 ] || printf '{"disableAllHooks":true}' > "$H/.claude/settings.json"
    hook='"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch '"$d"'/MARKER"}]}]}'
    case $c in
      D0|D1) s=$(printf '{%s}' "$hook");;
      D2) s=$(printf '{"disableAllHooks":false,%s}' "$hook");;
    esac
    (cd "$d" && HOME="$H" timeout 90 $CLAUDE -p ok --max-turns 1 --settings "$s" </dev/null >"$d/out.txt" 2>&1); ex=$?
    [ -e "$d/MARKER" ] && hit=$((hit+1))
    last=$(tail -1 "$d/out.txt" | cut -c1-60); rm -rf "$d" "$H"; i=$((i+1))
  done
  echo "$V $c | marker $hit/$N | last exit $ex | last output: $last"
done
