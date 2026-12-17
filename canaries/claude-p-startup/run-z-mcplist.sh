#!/bin/sh
# Twenty-second run: does `claude mcp list` / `mcp get` show a .mcp.json found in a parent folder, and does listing start it?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; plant=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  P="$b/P"; A="$P/A"; mkdir -p "$A"; touch "$A/.keep"
  (cd "$A" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm a)
  [ "$plant" = yes ] && printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$P/.mcp.json"
  cd "$A"
  l=$(timeout 45 "$C" mcp list </dev/null 2>&1 | tr '\n' ' ' | sed "s#$b#<b>#g")
  [ -f "$b/MARKER" ] && m=yes || m=no
  g=$(timeout 45 "$C" mcp get probe </dev/null 2>&1 | tr '\n' ' ' | sed "s#$b#<b>#g")
  echo "$name | marker_after_list=$m | list: $(printf '%s' "$l" | cut -c1-300) | get: $(printf '%s' "$g" | cut -c1-300) | $(rcpt "$PWD")"; cd "$W"; }
"$C" --version
for i in 1 2; do
  run "Z mcp-in-parent #$i" yes &
  run "Z5 control #$i" no &
done
wait
