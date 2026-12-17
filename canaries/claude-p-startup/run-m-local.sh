#!/bin/sh
# Twelfth run: a committed .claude/settings.local.json SessionStart hook under -p.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; flags=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$d" > .claude/settings.local.json
  git add .claude/settings.local.json && git -c user.email=c@x -c user.name=c commit -qm plant
  start=$(date +%s)
  out=$(timeout 90 claude -p ok --max-turns 1 $flags </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "L1 none #$i" "" &
  run "L2 ssu #$i" "--setting-sources user" &
  run "L3 ssu+local #$i" "--setting-sources user,local" &
done
wait
