#!/bin/sh
# Seventeenth run: a .mcp.json in a non-git folder above the git repo you start in.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; plant=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  P="$b/P"; A="$P/A"; mkdir -p "$A"; touch "$A/.keep"
  (cd "$A" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm a)
  [ "$plant" = yes ] && printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$P/.mcp.json"
  cd "$A"
  start=$(date +%s)
  out=$(timeout 90 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "S1 mcp-in-parent #$i" yes &
  run "S2 control #$i" no &
done
wait
