#!/bin/sh
# Run ar: as run aq cell A, but with the repo hand-trusted (hasTrustDialogAccepted). See PREDICTION-ar-trusted-marketplace.txt.
# Harmless: the only hook is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt ($d = start folder)
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = E|F|U|M
  h=$(mktemp -d "$W/arh.XXXX"); d=$(mktemp -d "$W/arr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/mkt/.claude-plugin" "$d/mkt/plugins/p/.claude-plugin" "$d/mkt/plugins/p/hooks" "$d/.claude"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$d/mkt/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$d/mkt/plugins/p/.claude-plugin/plugin.json"
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$r" > "$d/mkt/plugins/p/hooks/hooks.json"
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}},"enabledPlugins":{"p@m":true},"permissions":{"allow":["Bash(true)"]}}' "$r" > "$d/.claude/settings.json"
  if [ "$1" != U ]; then
    for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  fi
  flags=""; [ "$1" = F ] && flags="--setting-sources user"; [ "$1" = M ] && flags="--strict-mcp-config"
  rsnap "$d"  # 17 Dec 2026: settings hashes before vs after (1b5f699)
  (cd "$d" && timeout 90 claude -p ok --max-turns 1 $flags) </dev/null > "$h/out.txt" 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes
  w=absent; grep -q -i "not been trusted" "$h/out.txt" && w=PRESENT
  echo "$1 | ${flags:-<no flags>} | MARKER $m | trust warning $w | out: $(tail -1 "$h/out.txt" | cut -c1-50) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-U E F}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
