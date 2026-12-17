#!/bin/sh
# Run as: run ar cell E (hand-trusted folder, repo-shipped plugin) vs disableAllHooks in user settings, repo settings and --settings.
# See PREDICTION-as-trusted-disableallhooks.txt. Harmless: the only hook is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt ($d = start folder)
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = C|G|H|I
  h=$(mktemp -d "$W/ash.XXXX"); d=$(mktemp -d "$W/asr.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/mkt/.claude-plugin" "$d/mkt/plugins/p/.claude-plugin" "$d/mkt/plugins/p/hooks" "$d/.claude"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$d/mkt/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$d/mkt/plugins/p/.claude-plugin/plugin.json"
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$r" > "$d/mkt/plugins/p/hooks/hooks.json"
  extra=""; [ "$1" = H ] || [ "$1" = I ] && extra=',"disableAllHooks":false'
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}},"enabledPlugins":{"p@m":true}%s}' "$r" "$extra" > "$d/.claude/settings.json"
  for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  [ "$1" != C ] && printf '{"disableAllHooks":true}' > "$CLAUDE_CONFIG_DIR/settings.json"
  rsnap "$d"  # 17 Dec 05:4xZ: receipt shows settings hashes before vs after the run
  if [ "$1" = I ]; then
    (cd "$d" && timeout 90 claude -p ok --max-turns 1 --settings '{"disableAllHooks":true}') </dev/null > "$h/out.txt" 2>&1; fl="--settings disableAllHooks:true"
  else
    (cd "$d" && timeout 90 claude -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1; fl="<no flags>"
  fi
  m=no; [ -e "$r/MARKER" ] && m=yes
  echo "$1 | user dAH: $([ "$1" = C ] && echo unset || echo true) | repo dAH: $([ -n "$extra" ] && echo false || echo unset) | $fl | MARKER $m | out: $(tail -1 "$h/out.txt" | cut -c1-40) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-C G H I}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
