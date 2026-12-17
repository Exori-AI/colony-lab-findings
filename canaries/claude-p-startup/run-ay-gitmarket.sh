#!/bin/sh
# Run ay: a trusted repo declares a GIT marketplace (local bare repo via file:// URL, no network) and enables a plugin listed
# by relative path that bundles an MCP server. Does the server start under -p? Docs (plugins/loading, "Enabled in project
# settings but not installed"): such a plugin needs /reload-plugins, or CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1 for one -p run.
# Cells: C = directory marketplace (control, as run-ax C); G = git marketplace; S = git marketplace + CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1.
# R (added 04:17Z, after the first 2.1.283 run): as G, then MARKER removed and a second plain -p launch in the same config dir.
# U (added 04:20Z): as S (sync var set) but the folder is NOT trusted.
# K (added 04:35Z): as S, plus --strict-mcp-config. Q (added 04:35Z): as S, plus --setting-sources user.
# D (added 04:36Z): DIRECTORY marketplace (as C) + CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1 + --strict-mcp-config.
# B (added 04:49:03Z): as S, plus --bare.
# P (added 04:53:48Z): as K (strict + sync), then MARKER removed and a 2nd plain launch (no flag, no sync var), same repo and config dir.
# Also prints whether the config dir holds a clone of the marketplace afterwards. See PREDICTION-ay-gitmarket.txt.
# Harmless: the server command is `touch MARKER`. Fresh CLAUDE_CONFIG_DIR and HOME per cell. All cells trusted. 17 Dec 2026.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; W=${WORK:-/var/tmp}
claude --version
cell() {  # $1 = C|G|S
  h=$(mktemp -d "$W/ayh.XXXX"); d=$(mktemp -d "$W/ayr.XXXX"); g=$(mktemp -d "$W/ayg.XXXX"); git -C "$d" init -q; r=$(cd "$d" && pwd -P)
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/.claude"
  m="$g/src"; mkdir -p "$m/.claude-plugin" "$m/plugins/p/.claude-plugin"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$m/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$m/plugins/p/.claude-plugin/plugin.json"
  printf '{"mcpServers":{"probe":{"command":"sh","args":["-c","touch %s/MARKER"]}}}' "$r" > "$m/plugins/p/.mcp.json"
  (cd "$m" && git init -q && git add -A && git -c user.email=c@x -c user.name=c commit -qm m && git clone -q --bare . "$g/m.git")
  if [ "$1" = C ] || [ "$1" = D ]; then src=$(printf '{"source":"directory","path":"%s"}' "$m"); else src=$(printf '{"source":"git","url":"file://%s/m.git"}' "$g"); fi
  printf '{"extraKnownMarketplaces":{"m":{"source":%s}},"enabledPlugins":{"p@m":true}}' "$src" > "$d/.claude/settings.json"
  [ "$1" != U ] && for f in "$h/.claude.json" "$CLAUDE_CONFIG_DIR/.claude.json"; do printf '{"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "$r" > "$f"; done
  sync=""; case $1 in S|U|K|Q|D|B|P) sync=1;; esac
  fl=""; case $1 in K|D|P) fl="--strict-mcp-config";; esac; [ "$1" = Q ] && fl="--setting-sources user"; [ "$1" = B ] && fl="--bare"
  (cd "$d" && CLAUDE_CODE_SYNC_PLUGIN_INSTALL=$sync timeout 120 claude -p ok --max-turns 1 $fl) </dev/null > "$h/out.txt" 2>&1
  if [ "$1" = R ] || [ "$1" = P ]; then rm -f "$r/MARKER"; (cd "$d" && timeout 120 claude -p ok --max-turns 1) </dev/null > "$h/out.txt" 2>&1; fi  # R: G, then a 2nd plain launch, same config dir
  mk=no; [ -e "$r/MARKER" ] && mk=yes
  cl=no; find "$CLAUDE_CONFIG_DIR" -path '*marketplace*' -name marketplace.json 2>/dev/null | grep -q . && cl=yes
  ca=no; [ -d "$CLAUDE_CONFIG_DIR/plugins/cache/m/p" ] && ca=yes
  t=trusted; [ "$1" = U ] && t=untrusted; echo "$1 | $t | MARKER $mk | clone in config dir: $cl | cache: $ca | flag: ${fl:-none} | out: $(tail -1 "$h/out.txt" | cut -c1-40) | $(rcpt "$d")"
  rm -rf "$h" "$d" "$g"
}
for c in ${CELLS:-C G S}; do i=0; while [ $i -lt "$N" ]; do cell $c; i=$((i+1)); done; done
