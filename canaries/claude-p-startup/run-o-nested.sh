#!/bin/sh
# Fourteenth run: planted .claude/settings.json in a nested dir (vendored clone or plain dir) under an outer git repo.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; bgit=$2; rel=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  A="$b/A"; B="$A/vendor/B"; mkdir -p "$B/.claude" "$B/src"; (cd "$A" && git init -q && git config advice.addEmbeddedRepo false)
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$b" > "$B/.claude/settings.json"
  if [ "$bgit" = git ]; then (cd "$B" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm plant); fi
  (cd "$A" && git add -A && git -c user.email=c@x -c user.name=c commit -qm outer >/dev/null 2>&1)
  case $rel in A) cd "$A";; B) cd "$B";; Bsrc) cd "$B/src";; esac
  start=$(date +%s)
  out=$(timeout 90 claude -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "N1 git cwd=B #$i" git B &
  run "N2 git cwd=A #$i" git A &
  run "N3 git cwd=B/src #$i" git Bsrc &
  run "N4 plain cwd=B #$i" plain B &
  run "N5 plain cwd=B/src #$i" plain Bsrc &
done
wait
