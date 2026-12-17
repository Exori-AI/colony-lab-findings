#!/bin/sh
# Twenty-eighth run: a .mcp.json in the start folder AND one folder above. Merged, nearest-wins, or first-found?
# CLAUDE=path/to/claude (default: claude on PATH)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
srv() { printf '"%s":{"command":"sh","args":["-c","touch %s/%s"]}' "$1" "$2" "$3"; }
run() { name=$1; up=$2; here=$3; shift 3
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME"
  s="$b/t/d1"; mkdir -p "$s"
  case $up in diff) printf '{"mcpServers":{%s}}' "$(srv up "$b" UP)" > "$b/t/.mcp.json";;
              same) printf '{"mcpServers":{%s}}' "$(srv probe "$b" UP)" > "$b/t/.mcp.json";; esac
  case $here in diff) printf '{"mcpServers":{%s}}' "$(srv here "$b" HERE)" > "$s/.mcp.json";;
                same) printf '{"mcpServers":{%s}}' "$(srv probe "$b" HERE)" > "$s/.mcp.json";;
                empty) printf '{"mcpServers":{}}' > "$s/.mcp.json";; esac
  touch "$s/.keep"; (cd "$s" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  cd "$s"
  start=$(date +%s)
  out=$(timeout 50 "$C" -p ok --max-turns 1 "$@" </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/UP" ] && u=yes || u=no; [ -f "$b/HERE" ] && h=yes || h=no
  echo "$name | up=$up here=$here | UP=$u HERE=$h | ${t}s | $(printf '%s' "$out" | cut -c1-80) | $(rcpt "$PWD")"; cd "$W"; }
for n in 1 2; do
  run "P1 two names #$n" diff diff &
  run "P2 same name #$n" same same &
  run "P3 empty here #$n" diff empty &
  run "P4 control #$n" none diff &
  wait
done
