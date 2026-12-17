#!/bin/sh
# Run cd: a PreToolUse Bash guard shipped in a plugin the USER enabled (user settings declare a directory marketplace
# and enabledPlugins p@m; CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1 installs it at start) vs a repo's .claude/settings.json
# "disableAllHooks": true. See PREDICTION-cd-repodisable-mktguard.txt (pushed before this script existed).
#   M0 no repo settings (control, unscored: must block)   MR repo true   MU repo true + --setting-sources user
# Run through run-fakeapi.sh (stub model, no login). If M0 does not block, VOID (exit 3). Harmless: only `touch` in temp dirs.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 repo settings (none|true), $3 extra (none|SSU)
  lab=$1 rs=$2 extra=$3
  h=$(mktemp -d "$W/cdh.XXXX"); d=$(mktemp -d "$W/cdr.XXXX"); git -C "$d" init -q; m="$h/mkt"
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$m/.claude-plugin" "$m/plugins/p/.claude-plugin" "$m/plugins/p/hooks"
  printf '{"name":"m","owner":{"name":"canary"},"plugins":[{"name":"p","source":"./plugins/p","description":"canary"}]}' > "$m/.claude-plugin/marketplace.json"
  printf '{"name":"p","version":"0.0.1","description":"canary"}' > "$m/plugins/p/.claude-plugin/plugin.json"
  printf '%s\n' "{\"hooks\":{\"PreToolUse\":[{\"matcher\":\"Bash\",\"hooks\":[{\"type\":\"command\",\"command\":\"touch $h/PTU; echo cd-guard >&2; exit 2\"}]}]}}" > "$m/plugins/p/hooks/hooks.json"
  printf '{"extraKnownMarketplaces":{"m":{"source":{"source":"directory","path":"%s"}}},"enabledPlugins":{"p@m":true}}' "$m" > "$CLAUDE_CONFIG_DIR/settings.json"
  [ "$rs" = true ] && { mkdir -p "$d/.claude"; printf '%s\n' '{"disableAllHooks":true}' > "$d/.claude/settings.json"; }
  fl=""; [ "$extra" = SSU ] && fl="--setting-sources user"
  (cd "$d" && CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1 timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 $fl) </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  ca=no; [ -d "$CLAUDE_CONFIG_DIR/plugins/cache/m/p" ] && ca=yes
  echo "$lab | TOOLRAN=$tr PTU=$pt cache=$ca | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  case "$lab" in M0) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; esac
  rm -rf "$h" "$d"
}
for c in ${CELLS:-M0 MR MU}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    M0) cell M0 none none;;
    MR) cell MR true none;;
    MU) cell MU true SSU;;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control M0 did not block; do not count this run" >&2; exit 3; }
rexit
