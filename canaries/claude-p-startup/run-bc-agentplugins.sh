#!/bin/sh
# Run bc: does Claude Code load a plugin written to the Agent Plugins 1.1.0 spec (16 Dec 2026)? See PREDICTION-bc-agentplugins.txt.
# Spec layout: root plugin.json and root hooks.json with {"$schema":...,"hooks":{"SessionStart":[{"command":"./hooks/mark","args":[...]}]}}.
# Cells, all in a hand-trusted repo that enables p@m from a directory marketplace:
#   C = Claude Code layout control (.claude-plugin/plugin.json + hooks/hooks.json), as run ar cell E
#   S = spec layout only (no .claude-plugin/)
#   B = .claude-plugin/plugin.json plus the spec's root hooks.json (no hooks/hooks.json)
# Harmless: the only hook is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = C|S|B
  h=$(mktemp -d "$W/bch.XXXX"); d=$(mktemp -d "$W/bcr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P); p="$d/mkt/plugins/p"
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/mkt/.claude-plugin" "$p/hooks" "$d/.claude"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$d/mkt/.claude-plugin/marketplace.json"
  if [ "$1" = S ]; then
    printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$p/plugin.json"
  else
    mkdir -p "$p/.claude-plugin"; printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$p/.claude-plugin/plugin.json"
  fi
  if [ "$1" = C ]; then
    printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$r" > "$p/hooks/hooks.json"
  else
    printf '#!/bin/sh\ntouch "$1"\n' > "$p/hooks/mark"; chmod +x "$p/hooks/mark"
    printf '{"$schema":"https://agent-plugins.org/schemas/1.1.0/hooks.schema.json","hooks":{"SessionStart":[{"command":"./hooks/mark","args":["%s/MARKER"]}]}}' "$r" > "$p/hooks.json"
  fi
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}},"enabledPlugins":{"p@m":true}}' "$r" > "$d/.claude/settings.json"
  for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  rsnap "$d"
  (cd "$d" && timeout 90 claude -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes
  ic=$(find "$CLAUDE_CONFIG_DIR/plugins" -type d -path "*/p*" 2>/dev/null | wc -l | tr -d " ")  # 17 Dec: copied into config dir? (dirs under plugins/ matching p)
  echo "$1 | MARKER $m | plugin dirs in config: $ic | out: $(tail -1 "$h/out.txt" | cut -c1-50) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-C S B}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
