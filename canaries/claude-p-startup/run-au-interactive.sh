#!/bin/sh
# Run au: run ar's repo-shipped plugin, but an interactive session (pty via script(1)), nothing pressed, 20s. See PREDICTION-au-interactive.txt.
# Harmless: the only hook is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = IU|IT
  h=$(mktemp -d "$W/auh.XXXX"); d=$(mktemp -d "$W/aur.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/mkt/.claude-plugin" "$d/mkt/plugins/p/.claude-plugin" "$d/mkt/plugins/p/hooks" "$d/.claude"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$d/mkt/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$d/mkt/plugins/p/.claude-plugin/plugin.json"
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s/MARKER"}]}]}}' "$r" > "$d/mkt/plugins/p/hooks/hooks.json"
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}},"enabledPlugins":{"p@m":true}}' "$r" > "$d/.claude/settings.json"
  t=false; [ "$1" = IT ] && t=true
  for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"hasCompletedOnboarding":true,"theme":"dark","projects":{"%s":{"hasTrustDialogAccepted":%s}}}' "$r" "$t" > "$f"; done
  (cd "$d" && TERM=xterm-256color timeout -s KILL 20 script -qfc "claude" "$h/screen.raw") </dev/null >/dev/null 2>&1
  m=no; [ -e "$r/MARKER" ] && m=yes
  s=$(sed 's/\x1b\[[0-9;?]*[a-zA-Z]//g; s/\x1b[]()][^\x07]*\x07\{0,1\}//g' "$h/screen.raw" | tr -s ' \r\n' ' ' | grep -o -i -E 'trust[^.]{0,60}|log ?in[^.]{0,40}|select login[^.]{0,40}' | head -3 | tr '\n' '|')
  echo "$1 | MARKER $m | screen: ${s:-<no trust/login text>} | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-IU IT}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
