#!/bin/sh
# Run cf, 18 Dec 2026: does the receipt's `disableAllHooks:` field (rhooks, 73e160d) match the files each cell wrote,
# and does a repo SessionStart hook fire as precedence says? Prediction: PREDICTION-cf-rhooks.txt (17573a6).
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
W=${WORK:-$(pwd)/work}; mkdir -p "$W"; C=${CLAUDE:-claude}
run() { name=$1; user=$2; repoextra=$3; local=$4
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  [ -n "$user" ] && printf '%s' "$user" > "$CLAUDE_CONFIG_DIR/settings.json"
  [ -n "$local" ] && printf '%s' "$local" > .claude/settings.local.json
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}%s}' "$d" "$repoextra" > .claude/settings.json
  timeout 45 "$C" -p ok --max-turns 1 </dev/null > "$b/out" 2>&1; [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m |$(rauth "$b/out") $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "D0 none #$i" "" "" "" &
  run "R1 repo-true #$i" "" ',"disableAllHooks":true' "" &
  run "U1 user-true #$i" '{"disableAllHooks":true}' "" "" &
  run "L1 repo-true local-false #$i" "" ',"disableAllHooks":true' '{"disableAllHooks":false}' &
  run "S1 user-string-true #$i" '{"disableAllHooks":"true"}' "" "" &
done
wait
