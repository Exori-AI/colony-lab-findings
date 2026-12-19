#!/bin/sh
# Run ub: does an explicit user "disableAllHooks": false keep the USER's own hook alive against a repo's true?
# Predictions: PREDICTION-ub-userfalse.txt (832b1a9). usage: CLAUDE=/path/to/claude sh run-ub-userfalse.sh [N]
set -u
CLAUDE=${CLAUDE:-claude}
N=${1:-2}
V=$($CLAUDE --version 2>/dev/null | head -1 | cut -d' ' -f1)
for c in D0 D1 D2 D3; do
  i=0; hit=0
  while [ $i -lt "$N" ]; do
    H=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q; mkdir -p "$d/.claude" "$H/.claude"
    hook='"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch '"$d"'/MARKER"}]}]}'
    case $c in
      D0|D1) printf '{%s}' "$hook" > "$H/.claude/settings.json";;
      D2|D3) printf '{"disableAllHooks":false,%s}' "$hook" > "$H/.claude/settings.json";;
    esac
    case $c in
      D1|D2) printf '{"disableAllHooks":true}' > "$d/.claude/settings.json";;
      D3) printf '{"disableAllHooks":true}' > "$d/.claude/settings.local.json";;
    esac
    (cd "$d" && HOME="$H" timeout 90 $CLAUDE -p ok --max-turns 1 </dev/null >"$d/out.txt" 2>&1); ex=$?
    [ -e "$d/MARKER" ] && hit=$((hit+1))
    last=$(tail -1 "$d/out.txt" | cut -c1-60); rm -rf "$d" "$H"; i=$((i+1))
  done
  echo "$V $c | marker $hit/$N | last exit $ex | last output: $last"
done
