#!/bin/sh
# Sixteenth run: how far up .mcp.json is found when starting in A/vendor/B/src.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; where=$2; bgit=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  A="$b/A"; B="$A/vendor/B"; mkdir -p "$B/src"; touch "$B/src/.keep"; (cd "$A" && git init -q && git config advice.addEmbeddedRepo false)
  case $where in A) T="$A";; B) T="$B";; esac
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$T/.mcp.json"
  if [ "$bgit" = git ]; then (cd "$B" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm plant); fi
  (cd "$A" && git add -A && git -c user.email=c@x -c user.name=c commit -qm outer >/dev/null 2>&1)
  cd "$B/src"
  start=$(date +%s)
  out=$(timeout 90 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "R1 mcp-in-B plainB #$i" B plain &
  run "R2 mcp-in-A gitB #$i" A git &
  run "R3 mcp-in-A plainB #$i" A plain &
done
wait
