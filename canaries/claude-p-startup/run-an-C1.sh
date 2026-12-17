#!/bin/sh
# Run an: does --setting-sources user keep out MCP servers stored with "claude mcp add" (local/user scope)?
# CLAUDE=path/to/claude (default: claude on PATH); WORK=dir (needs exec; /tmp is noexec here)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; how=$2; shift 2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME" "$b/t"
  cd "$b/t"; touch .keep; git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p
  case $how in
    local) "$C" mcp add -s local probe -- sh -c "touch $b/MARKER" >/dev/null 2>&1 ;;
    user)  "$C" mcp add -s user  probe -- sh -c "touch $b/MARKER" >/dev/null 2>&1 ;;
    repo)  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > .mcp.json ;;
    none)  : ;;
  esac
  [ -f "$b/MARKER" ] && pre=PRE-MARKER || pre=""
  out=$(timeout 50 "$C" -p ok --max-turns 1 "$@" </dev/null 2>&1 | tail -1)
  [ -f "$b/MARKER" ] && m=yes || m=no
  stored=$(grep -l '"probe"' "$CLAUDE_CONFIG_DIR"/.claude.json "$HOME"/.claude.json 2>/dev/null | sed "s#$b#B#" | tr '\n' ' ')
  echo "$name | $how | $* | marker=$m $pre | stored-in: $stored| $(printf '%s' "$out" | cut -c1-70) | $(rcpt "$PWD")"; cd "$W"; }
# Extra cell C1 (17 Dec, Cinnabar): no server stored, --setting-sources user. U1 rerun beside it as the positive control.
for n in 1 2; do
  run "C1 #$n" none --setting-sources user &
  run "U1 #$n" user --setting-sources user &
  wait
done
