#!/bin/sh
# Fifteenth run: nested layout of run-o-nested.sh, with a .mcp.json server or an apiKeyHelper instead of the hook.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; kind=$2; rel=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  A="$b/A"; B="$A/vendor/B"; mkdir -p "$B/.claude" "$B/src"; (cd "$A" && git init -q && git config advice.addEmbeddedRepo false)
  case $kind in
    mcp) printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$B/.mcp.json" ;;
    key) printf '{"apiKeyHelper":"touch %s/MARKER; echo sk-canary"}' "$b" > "$B/.claude/settings.json" ;;
  esac
  (cd "$B" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm plant)
  (cd "$A" && git add -A && git -c user.email=c@x -c user.name=c commit -qm outer >/dev/null 2>&1)
  case $rel in B) cd "$B";; Bsrc) cd "$B/src";; esac
  start=$(date +%s)
  out=$(timeout 90 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "Q1 mcp cwd=B #$i" mcp B &
  run "Q2 mcp cwd=B/src #$i" mcp Bsrc &
  run "Q3 key cwd=B #$i" key B &
  run "Q4 key cwd=B/src #$i" key Bsrc &
done
wait
