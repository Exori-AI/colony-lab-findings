#!/bin/sh
# Twenty-sixth run: can a user-level settings key keep a parent .mcp.json's server from starting in -p,
# while project settings stay on? (--setting-sources user does it, but drops all project settings.)
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; k=$2; us=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  [ -n "$us" ] && printf '%s' "$us" > "$CLAUDE_CONFIG_DIR/settings.json"
  s="$b/t"; i=1; while [ $i -le "$k" ]; do s="$s/d$i"; i=$((i+1)); done; mkdir -p "$s"
  touch "$s/.keep"; (cd "$s" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$b/t/.mcp.json"
  cd "$s"
  timeout 50 "$C" -p ok --max-turns 1 </dev/null > "$b/out.txt" 2>&1
  [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | K=$k | user settings=${us:-none} | marker=$m | $(rcpt "$PWD")"; cd "$W"; }
for n in 1 2; do
  run "N0 #$n" 1 "" &
  run "E1 #$n" 1 '{"enableAllProjectMcpServers":false}' &
  run "E2 #$n" 1 '{"disabledMcpjsonServers":["probe"]}' &
  run "E3 #$n" 25 '{"disabledMcpjsonServers":["probe"]}' &
done; wait
