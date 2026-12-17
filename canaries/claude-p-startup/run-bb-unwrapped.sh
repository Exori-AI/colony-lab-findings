#!/bin/sh
# Run bb: does a PROJECT .mcp.json WITHOUT the mcpServers wrapper start its server under claude -p? (The plugins/components
# doc allows the unwrapped form for plugin .mcp.json; I found no statement for project files.) Cells: P = wrapped control,
# U = unwrapped. Trusted folder, fresh HOME + CLAUDE_CONFIG_DIR. Server = `touch MARKER`. See PREDICTION-bb.txt. 17 Dec 2026.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {
  h=$(mktemp -d "$W/bbh.XXXX"); d=$(mktemp -d "$W/bbr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  if [ "$1" = P ]; then printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$d/.mcp.json"
  else printf '{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}' "$r" > "$d/.mcp.json"; fi
  for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  (cd "$d" && timeout 120 claude -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1
  mk=no; [ -e "$r/MARKER" ] && mk=yes
  echo "$1 | MARKER $mk | out: $(tail -1 "$h/out.txt" | cut -c1-60) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-P U}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
