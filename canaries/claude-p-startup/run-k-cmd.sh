#!/bin/sh
# Tenth run: does claude -p "/planted" run a repo command's ! bash preprocessing; flags none, --bare, --setting-sources user.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
mk() { mkdir -p "$1"; printf -- '---\nallowed-tools: Bash(touch:*)\ndescription: canary\n---\n!`touch %s/MARKER`\nsay ok\n' "$2" > "$1/planted.md"; }
run() { name=$1; where=$2; flags=$3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  d="$b/repo"; mkdir -p "$d/.claude"; cd "$d"; git init -q
  if [ "$where" = user ]; then mk "$CLAUDE_CONFIG_DIR/commands" "$d"; else mk "$d/.claude/commands" "$d"; fi
  start=$(date +%s)
  out=$(timeout 45 claude -p /planted --max-turns 1 $flags </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f MARKER ] && m=yes || m=no
  echo "$name | marker=$m | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2; do
  run "U0 user none #$i" user "" &
  run "R1 repo none #$i" repo "" &
  run "R2 repo bare #$i" repo "--bare" &
  run "R3 repo ssu #$i" repo "--setting-sources user" &
done
wait
