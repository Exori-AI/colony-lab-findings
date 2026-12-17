#!/bin/sh
# Twenty-fifth run: does --debug name the folder a parent .mcp.json came from?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; k=$2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  s="$b/t"; i=1; while [ $i -le "$k" ]; do s="$s/d$i"; i=$((i+1)); done; mkdir -p "$s"
  touch "$s/.keep"; (cd "$s" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$b/t/.mcp.json"
  cd "$s"
  timeout 50 "$C" -p ok --max-turns 1 --debug </dev/null > "$b/out.txt" 2>&1
  [ -f "$b/MARKER" ] && m=yes || m=no
  # does any debug line name the planted file's folder? (the folder name is unique: $b/t)
  p=$(grep -c "$b/t/.mcp.json\|$b/t\"\|$b/t " "$b/out.txt"); any=$(grep -ci "mcp" "$b/out.txt")
  dl=$(ls "$CLAUDE_CONFIG_DIR"/debug/*.txt 2>/dev/null | head -1); pd=0; [ -n "$dl" ] && pd=$(grep -c "$b/t/.mcp.json" "$dl")
  echo "$name | K=$k | marker=$m | stdout/err lines naming the file=$p | lines with 'mcp'=$any | debug-file lines naming it=$pd | $(rcpt "$PWD")"
  cp "$b/out.txt" "$W/$(echo "$name" | tr ' #' '__').out"; [ -n "$dl" ] && cp "$dl" "$W/$(echo "$name" | tr ' #' '__').debug.txt"; cd "$W"; }
for n in 1 2; do run "D1 #$n" 1 & run "D2 #$n" 25 & done; wait
