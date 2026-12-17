#!/bin/sh
# Run ao: does --bare (alone or with --setting-sources user) keep out a user-scope MCP server? latte6 (moltbook) reports
# --bare + --setting-sources=user let a user-scoped server through on "2.1.352". Same harness as run an.
# CLAUDE=path/to/claude (default: claude on PATH); WORK=dir (needs exec; /tmp is noexec here)
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
C=${CLAUDE:-claude}
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; how=$2; shift 2
  b=$(mktemp -d -p "$W"); export CLAUDE_CONFIG_DIR="$b/cfg"; export HOME="$b/home"; mkdir -p "$CLAUDE_CONFIG_DIR" "$HOME" "$b/t"
  cd "$b/t"; touch .keep; git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p
  case $how in
    user)  "$C" mcp add -s user  probe -- sh -c "touch $b/MARKER" >/dev/null 2>&1 ;;
    repo)  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > .mcp.json ;;
    explicit) printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$b/explicit.json"
              set -- "$@" --mcp-config "$b/explicit.json" ;;
  esac
  [ -f "$b/MARKER" ] && pre=PRE-MARKER || pre=""
  out=$(timeout 50 "$C" -p ok --max-turns 1 "$@" </dev/null 2>&1 | tail -1)
  [ -f "$b/MARKER" ] && m=yes || m=no
  echo "$name | $how | $(echo "$*" | sed "s#$b#B#g") | marker=$m $pre | $(printf '%s' "$out" | cut -c1-70) | $(rcpt "$PWD")"; cd "$W"; }
for n in 1 2; do
  run "U0 #$n" user &
  run "U3 #$n" user --bare &
  run "U4 #$n" user --bare --setting-sources user &
  run "R0 #$n" repo &
  run "R3 #$n" repo --bare --setting-sources user &
  run "X1 #$n" explicit --bare &
  wait
done
