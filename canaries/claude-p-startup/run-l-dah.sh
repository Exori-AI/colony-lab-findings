#!/bin/sh
# Eleventh run: does a repo's disableAllHooks:false beat the user's true? SessionStart hook in repo settings.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; user=$2; repoextra=$3; sett=$4
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  [ -n "$user" ] && printf '%s' "$user" > "$CLAUDE_CONFIG_DIR/settings.json"
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}%s}' "$d" "$repoextra" > .claude/settings.json
  start=$(date +%s)
  out=$(timeout 45 claude -p ok --max-turns 1 --settings "$sett" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3; do
  run "D0 none #$i" "" "" '{}' &
  run "A1 user-true repo-false #$i" '{"disableAllHooks":true}' ',"disableAllHooks":false' '{}' &
  run "B1 user-true repo-nokey #$i" '{"disableAllHooks":true}' "" '{}' &
  run "C1 flag-true repo-false #$i" "" ',"disableAllHooks":false' '{"disableAllHooks":true}' &
done
wait
