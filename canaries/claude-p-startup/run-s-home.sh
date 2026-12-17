#!/bin/sh
# Eighteenth run: does the .mcp.json search above the start folder stop at $HOME?
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; where=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME/proj"
  touch "$HOME/proj/.keep"; (cd "$HOME/proj" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  case $where in home) T="$HOME";; above) T="$b";; none) T="";; esac
  [ -n "$T" ] && printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$T/.mcp.json"
  cd "$HOME/proj"
  start=$(date +%s)
  out=$(timeout 90 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "T1 mcp-in-HOME #$i" home &
  run "T2 mcp-above-HOME #$i" above &
  run "T3 control #$i" none &
done
wait
