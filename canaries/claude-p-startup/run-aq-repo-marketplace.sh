#!/bin/sh
# Run aq: does a repo-declared plugin marketplace get a plugin SessionStart hook run under claude -p? See PREDICTION-aq-repo-marketplace.txt.
# Harmless: the only hook is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell; nothing touches your real config.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"  # 17 Dec 2026: result lines end with the start receipt ($d = start folder)
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
mkplug() {  # $1 = dir to hold marketplace m with plugin p; $2 = marker path
  mkdir -p "$1/.claude-plugin" "$1/plugins/p/.claude-plugin" "$1/plugins/p/hooks"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$1/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$1/plugins/p/.claude-plugin/plugin.json"
  printf '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"touch %s"}]}]}}' "$2" > "$1/plugins/p/hooks/hooks.json"
}
cell() {  # $1 = A|B|C|D
  h=$(mktemp -d "$W/aqh.XXXX"); d=$(mktemp -d "$W/aqr.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  flags=""; case $1 in B|D) flags="--setting-sources user";; esac
  case $1 in
    A|B) mkplug "$d/mkt" "$d/MARKER"; mkdir -p "$d/.claude"
         printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s/mkt"}}},"enabledPlugins":{"p@m":true}}' "$d" > "$d/.claude/settings.json" ;;
    C|D) mkplug "$h/mkt" "$d/MARKER"
         (cd "$h" && claude plugin marketplace add "$h/mkt" && claude plugin install p@m) </dev/null > "$h/install.txt" 2>&1 ;;
  esac
  rsnap "$d"  # 17 Dec 2026: settings hashes before vs after (1b5f699)
  (cd "$d" && timeout 90 claude -p ok --max-turns 1 $flags) </dev/null > "$h/out.txt" 2>&1
  m=no; [ -e "$d/MARKER" ] && m=yes
  echo "$1 | ${flags:-<no flags>} | MARKER $m | install: $(tail -1 "$h/install.txt" 2>/dev/null | cut -c1-70) | out: $(tail -1 "$h/out.txt" | cut -c1-50) | $(rcpt "$d")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-A B C D}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
