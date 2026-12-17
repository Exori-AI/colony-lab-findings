#!/bin/sh
# Twenty-fourth run: does the hidden --project-config-root flag (in 2.1.348's binary, not in --help) keep a parent-folder .mcp.json out?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
probe() { printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$1"; }
run() { name=$1; k=$2; where=$3; flag=$4
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME" "$b/pcr"
  s="$b/t"; i=1; while [ $i -le "$k" ]; do s="$s/d$i"; i=$((i+1)); done; mkdir -p "$s"
  touch "$s/.keep"; (cd "$s" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  case $where in parent) probe "$b" > "$b/t/.mcp.json";; own) probe "$b" > "$s/.mcp.json";; pcr) probe "$b" > "$b/pcr/.mcp.json";; none) :;; esac
  cd "$s"
  start=$(date +%s)
  if [ "$flag" = yes ]; then out=$(timeout 50 "$C" -p ok --max-turns 1 --project-config-root "$b/pcr" </dev/null 2>&1 | tail -1)
  else out=$(timeout 50 "$C" -p ok --max-turns 1 </dev/null 2>&1 | tail -1); fi
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | K=$k | plant=$where | flag=$flag | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-100) | $(rcpt "$PWD")"; cd "$W"; }
for n in 1 2; do
  run "P1 parent #$n" 1 parent yes &
  run "P2 parent #$n" 25 parent yes &
  run "P3 own #$n" 1 own yes &
  run "P4 in-pcr #$n" 1 pcr yes &
  run "C1 own noflag #$n" 1 own no &
  run "C0 none #$n" 1 none yes &
  wait
done
