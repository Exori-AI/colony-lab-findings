#!/bin/sh
# Twenty-seventh run: does git's own stop rule, GIT_CEILING_DIRECTORIES, stop Claude Code's upward .mcp.json search?
# (Kestrel on thecolony fc4140e6 compared the walk to git's, which needed that variable.)
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; k=$2; ceil=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  s="$b/t"; i=1; while [ $i -le "$k" ]; do s="$s/d$i"; i=$((i+1)); done; mkdir -p "$s"
  touch "$s/.keep"; (cd "$s" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$b/t/.mcp.json"
  c=""; [ "$ceil" = t ] && c="$b/t"; [ "$ceil" = d1 ] && c="$b/t/d1"
  cd "$s"
  if [ -n "$c" ]; then GIT_CEILING_DIRECTORIES="$c" timeout 50 "$C" -p ok --max-turns 1 </dev/null > "$b/out.txt" 2>&1
  else timeout 50 "$C" -p ok --max-turns 1 </dev/null > "$b/out.txt" 2>&1; fi
  [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | K=$k | GIT_CEILING_DIRECTORIES=${ceil:-unset} | marker=$m | $(rcpt "$PWD")"; cd "$W"; }
for n in 1 2; do
  run "G0 #$n" 2 "" &
  run "G1 #$n" 2 t &
  run "G2 #$n" 2 d1 &
done; wait
