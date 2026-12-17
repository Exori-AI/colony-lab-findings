#!/bin/sh
# Twenty-third run: how far up is .mcp.json found, and do the three flags hold at depth 1 and 25?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
C=${CLAUDE:-claude}
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"; RCPT_V=$("$C" --version 2>/dev/null | head -1 | cut -d' ' -f1)
# 17 Dec 2026: each line ends with the receipt (version, start after pwd -P, every .mcp.json up to / with sha256 + names).
# No AUTH-FAIL flag here: HOME is throwaway on purpose, so every cell is "Not logged in"; markers need no login.
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; k=$2; plant=$3; shift 3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  s="$b/t"; i=1; while [ $i -le "$k" ]; do s="$s/d$i"; i=$((i+1)); done; mkdir -p "$s"
  touch "$s/.keep"; (cd "$s" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  [ "$plant" = yes ] && printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$b/t/.mcp.json"
  cd "$s"
  start=$(date +%s)
  out=$(timeout 50 "$C" -p ok --max-turns 1 "$@" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | K=$k | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-80) | $(rcpt "$s")"; cd "$W"; }
for n in 1 2; do
  run "A1 #$n" 1 yes &
  run "A2 #$n" 5 yes &
  run "A3 #$n" 10 yes &
  run "A4 #$n" 25 yes &
  run "F1 ssu #$n" 1 yes --setting-sources user &
  run "F2 ssu #$n" 25 yes --setting-sources user &
  run "F3 strict #$n" 1 yes --strict-mcp-config &
  run "F4 strict #$n" 25 yes --strict-mcp-config &
  run "F5 bare #$n" 1 yes --bare &
  run "F6 bare #$n" 25 yes --bare &
  run "F7 dah #$n" 25 yes --settings '{"disableAllHooks":true}' &
  run "C0 control #$n" 25 no &
  wait
done
