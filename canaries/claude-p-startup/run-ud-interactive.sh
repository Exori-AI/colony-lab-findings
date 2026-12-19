#!/bin/sh
# Run ud: ua/uc cells in an interactive session (pty via script(1), trust pre-accepted, never logged in, killed after 20 s).
# Predictions: PREDICTION-ud-interactive.txt (dda7ec7). usage: CLAUDE=/path/to/claude sh run-ud-interactive.sh [N]
set -u
CLAUDE=${CLAUDE:-claude}
N=${1:-2}
V=$($CLAUDE --version 2>/dev/null | head -1 | cut -d' ' -f1)
for c in I0 I1 I2 I3 I4; do
  i=0; hit=0
  while [ $i -lt "$N" ]; do
    H=$(mktemp -d -p /var/tmp); d=$(mktemp -d -p /var/tmp); git -C "$d" init -q; mkdir -p "$d/.claude" "$H/.claude"
    printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}},"hasCompletedOnboarding":true}' "$d" > "$H/.claude.json"
    [ $c = I0 ] || printf '{"disableAllHooks":true}' > "$H/.claude/settings.json"
    hook='"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch '"$d"'/MARKER"}]}]}'
    flag=""
    case $c in
      I0) printf '{%s}' "$hook" > "$d/.claude/settings.json";;
      I1) printf '{"disableAllHooks":false,%s}' "$hook" > "$d/.claude/settings.json";;
      I2) printf '{"disableAllHooks":false,%s}' "$hook" > "$d/.claude/settings.local.json";;
      I3) flag=$(printf '{%s}' "$hook");;
      I4) flag=$(printf '{"disableAllHooks":false,%s}' "$hook");;
    esac
    if [ -n "$flag" ]; then cmd="$CLAUDE --settings '$flag'"; else cmd="$CLAUDE"; fi
    (cd "$d" && HOME="$H" TERM=xterm timeout 20 script -qec "$cmd" /dev/null </dev/null >"$d/tty.txt" 2>&1)
    [ -e "$d/MARKER" ] && hit=$((hit+1))
    seen=$(tr -cd '[:print:]' < "$d/tty.txt" | grep -o 'Not logged in' | head -1)
    rm -rf "$d" "$H"; i=$((i+1))
  done
  echo "$V $c | marker $hit/$N | last tty: ${seen:-no 'Not logged in' seen}"
done
