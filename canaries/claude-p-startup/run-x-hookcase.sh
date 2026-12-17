#!/bin/sh
# Does a miscased key in a repo's .claude/settings.json still run a SessionStart hook? Marker = touch MARKER.
set -u
CLAUDE=${CLAUDE:-claude}
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"; RCPT_V=$($CLAUDE --version 2>/dev/null | head -1 | cut -d' ' -f1)  # 17 Dec 2026: receipts
export HOME=$(mktemp -d)  # throwaway HOME: never logged in
N=${1:-3}
$CLAUDE --version
for c in control outerHooks innerHooks sessionStart SESSIONSTART; do
  i=0; hit=0
  while [ $i -lt "$N" ]; do
    d=$(mktemp -d); git -C "$d" init -q; mkdir -p "$d/.claude"
    O=hooks; I=hooks; E=SessionStart
    case $c in outerHooks) O=Hooks;; innerHooks) I=Hooks;; sessionStart) E=sessionStart;; SESSIONSTART) E=SESSIONSTART;; esac
    printf '{"%s":{"%s":[{"%s":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$O" "$E" "$I" "$d" > "$d/.claude/settings.json"
    (cd "$d" && timeout 90 $CLAUDE -p ok --max-turns 1 </dev/null >"$d/out.txt" 2>&1)
    [ -e "$d/MARKER" ] && hit=$((hit+1))
    last=$(tail -1 "$d/out.txt" | cut -c1-60); r=$(rcpt "$d"); rm -rf "$d"; i=$((i+1))
  done
  echo "$c | marker $hit/$N | last output: $last | last receipt: $r"
done
