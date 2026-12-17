#!/bin/sh
# Run at: a repo-shipped plugin that bundles an MCP server (no hooks). See PREDICTION-at-plugin-mcp.txt.
# Harmless: the server command is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt ($d = start folder)
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = V|J|K|L
  h=$(mktemp -d "$W/ath.XXXX"); d=$(mktemp -d "$W/atr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/mkt/.claude-plugin" "$d/mkt/plugins/p/.claude-plugin" "$d/.claude"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$d/mkt/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$d/mkt/plugins/p/.claude-plugin/plugin.json"
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$d/mkt/plugins/p/.mcp.json"
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}},"enabledPlugins":{"p@m":true}}' "$r" > "$d/.claude/settings.json"
  if [ "$1" != V ]; then
    for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  fi
  flags=""; [ "$1" = K ] && flags="--strict-mcp-config"; [ "$1" = L ] && flags="--setting-sources user"
  rsnap "$d"  # 17 Dec 2026: settings hashes before vs after (1b5f699)
  (cd "$d" && timeout 90 claude -p ok --max-turns 1 $flags) </dev/null > "$h/out.txt" 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes
  echo "$1 | $([ "$1" = V ] && echo untrusted || echo trusted) | ${flags:-<no flags>} | MARKER $m | out: $(tail -1 "$h/out.txt" | cut -c1-40) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-V J K L}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
