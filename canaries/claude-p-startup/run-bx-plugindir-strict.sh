#!/bin/sh
# Run bx: a --plugin-dir plugin (outside the start folder) that bundles an MCP server. See PREDICTION-bx-plugindir-strict.txt.
# Harmless: the server command is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell. CLAUDE=<binary> picks the version.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 = P|Q|U
  h=$(mktemp -d "$W/bxh.XXXX"); d=$(mktemp -d "$W/bxr.XXXX"); pd=$(mktemp -d "$W/bxp.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$pd/.claude-plugin"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$pd/.claude-plugin/plugin.json"
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$pd/.mcp.json"
  if [ "$1" != U ]; then
    for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  fi
  flags="--plugin-dir $pd"; [ "$1" = Q ] && flags="$flags --strict-mcp-config"
  (cd "$d" && timeout 90 "$C" -p ok --max-turns 1 $flags) </dev/null > "$h/out.txt" 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes
  echo "$1 | $([ "$1" = U ] && echo untrusted || echo trusted) | $(echo "$flags" | sed "s#$pd#<pd>#") | MARKER $m | out: $(tail -1 "$h/out.txt" | cut -c1-40) | $(rcpt "$d" | sed "s#$W/[a-z]*\.[A-Za-z0-9]*#<d>#g")"
  rm -rf "$h" "$d" "$pd"
}
for c in ${CELLS:-P Q U}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
