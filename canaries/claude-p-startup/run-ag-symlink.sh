#!/bin/sh
# Twenty-ninth run: start folder reached through a symlink. Does the .mcp.json walk go up the real path or the typed one?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
srv() { printf '{"mcpServers":{"%s":{"command":"sh","args":["-c","touch %s/%s"]}}}' "$1" "$2" "$3"; }
run() { name=$1; where=$2; shift 2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  mkdir -p "$b/real/repo" "$b/lex"
  srv upreal "$b" UPREAL > "$b/real/.mcp.json"; srv uplex "$b" UPLEX > "$b/lex/.mcp.json"
  ln -s "$b/real/repo" "$b/lex/link"
  touch "$b/real/repo/.keep"; (cd "$b/real/repo" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  case $where in link) cd "$b/lex/link";; real) cd "$b/real/repo";; lex) cd "$b/lex";; esac
  pw=$PWD
  out=$(timeout 50 "$C" -p ok --max-turns 1 "$@" </dev/null 2>&1 | tail -1)
  [ -f "$b/UPREAL" ] && r=yes || r=no; [ -f "$b/UPLEX" ] && l=yes || l=no
  echo "$name | PWD=...${pw#$b} | UPREAL=$r UPLEX=$l | $(printf '%s' "$out" | cut -c1-60) | $(rcpt "$PWD")"; cd "$W"; }
for n in 1 2; do
  run "S1 via symlink #$n" link &
  run "S2 real path #$n" real &
  run "S3 lex parent #$n" lex &
  wait
done
