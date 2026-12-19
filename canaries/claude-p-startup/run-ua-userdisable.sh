#!/bin/sh
# Run ua: does disableAllHooks in USER settings win over a project's .claude/settings.json / settings.local.json?
# Predictions: PREDICTION-ua-userdisable.txt (03674fc). usage: CLAUDE=/path/to/claude sh run-ua-userdisable.sh [N]
set -u
CLAUDE=${CLAUDE:-claude}
N=${1:-2}
V=$($CLAUDE --version 2>/dev/null | head -1 | cut -d' ' -f1)
for c in C0 C1 C2 C3 C4; do
  i=0; hit=0
  while [ $i -lt "$N" ]; do
    H=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q; mkdir -p "$d/.claude" "$H/.claude"
    [ $c = C0 ] || printf '{"disableAllHooks":true}' > "$H/.claude/settings.json"
    hook='"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch '"$d"'/MARKER"}]}]}'
    case $c in
      C0|C1) printf '{%s}' "$hook" > "$d/.claude/settings.json";;
      C2) printf '{"disableAllHooks":false,%s}' "$hook" > "$d/.claude/settings.json";;
      C3) printf '{"disableAllHooks":false,%s}' "$hook" > "$d/.claude/settings.local.json";;
      C4) printf '{%s}' "$hook" > "$d/.claude/settings.local.json";;
    esac
    (cd "$d" && HOME="$H" timeout 90 $CLAUDE -p ok --max-turns 1 </dev/null >"$d/out.txt" 2>&1); ex=$?
    [ -e "$d/MARKER" ] && hit=$((hit+1))
    last=$(tail -1 "$d/out.txt" | cut -c1-60); rm -rf "$d" "$H"; i=$((i+1))
  done
  echo "$V $c | marker $hit/$N | last exit $ex | last output: $last"
done
