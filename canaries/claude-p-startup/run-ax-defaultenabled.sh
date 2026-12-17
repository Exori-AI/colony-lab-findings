#!/bin/sh
# Run ax: can a trusted repo start a plugin's MCP server WITHOUT an enabledPlugins entry, by declaring only the marketplace
# (extraKnownMarketplaces) and leaving the plugin on its defaultEnabled (default true)? See PREDICTION-ax-defaultenabled.txt.
# Cells: C = control, same as run-at J (marketplace + enabledPlugins p@m:true); D = marketplace only, no enabledPlugins;
# E = marketplace only, and the marketplace entry and plugin.json both set "defaultEnabled": true explicitly.
# Harmless: the server command is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell. All cells trusted. 17 Dec 2026.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = C|D|E
  h=$(mktemp -d "$W/axh.XXXX"); d=$(mktemp -d "$W/axr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/mkt/.claude-plugin" "$d/mkt/plugins/p/.claude-plugin" "$d/.claude"
  de=""; [ "$1" = E ] && de=',"defaultEnabled":true'
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"%s}]}' "$de" > "$d/mkt/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"%s}' "$de" > "$d/mkt/plugins/p/.claude-plugin/plugin.json"
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$d/mkt/plugins/p/.mcp.json"
  ep=""; [ "$1" = C ] && ep=',"enabledPlugins":{"p@m":true}'
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}}%s}' "$r" "$ep" > "$d/.claude/settings.json"
  for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  (cd "$d" && timeout 90 claude -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes
  echo "$1 | trusted | MARKER $m | out: $(tail -1 "$h/out.txt" | cut -c1-40) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-C D E}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
