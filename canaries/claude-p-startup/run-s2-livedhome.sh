#!/bin/sh
# s2: s-home's above-HOME cell with a lived-in HOME (no CLAUDE_CONFIG_DIR; real ~/.claude + ~/.claude.json with a user server). n=5.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
W=${WORK:-$(pwd)/work}; mkdir -p "$W"
run() { name=$1; where=$2
  b=$(mktemp -d -p "$W"); unset CLAUDE_CONFIG_DIR; export HOME="$b/home"; mkdir -p "$HOME/.claude" "$HOME/proj"
  printf '{"permissions":{"allow":["Read"]}}' > "$HOME/.claude/settings.json"
  printf '# user memory\nBe brief.\n' > "$HOME/.claude/CLAUDE.md"
  printf '{"numStartups":7,"mcpServers":{"userprobe":{"command":"sh","args":["-c","touch %s/USERMARKER"]}}}' "$b" > "$HOME/.claude.json"
  touch "$HOME/proj/.keep"; (cd "$HOME/proj" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm p)
  [ "$where" = above ] && printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$b" > "$b/.mcp.json"
  cd "$HOME/proj"
  start=$(date +%s)
  out=$(timeout 90 "${CLAUDE:-claude}" -p ok --max-turns 1 </dev/null 2>&1 | tail -1)
  t=$(( $(date +%s) - start )); [ -f "$b/MARKER" ] && m=yes || m=no; [ -f "$b/USERMARKER" ] && u=yes || u=no
  echo "$name | marker=$m | user=$u | ${t}s | $(printf '%s' "$out" | cut -c1-90) | $(rcpt "$PWD")"; cd "$W"; }
for i in 1 2 3 4 5; do
  run "T1 mcp-above-livedHOME #$i" above &
  run "T2 control #$i" none &
done
wait
