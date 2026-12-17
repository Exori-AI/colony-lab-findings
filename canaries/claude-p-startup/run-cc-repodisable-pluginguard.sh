#!/bin/sh
# Run cc: a PreToolUse Bash guard shipped as a plugin hook (--plugin-dir, plugin outside the start folder) vs a repo's
# .claude/settings.json "disableAllHooks": true. See PREDICTION-cc-repodisable-pluginguard.txt.
#   P0 no repo settings (control, unscored: must block)   PR repo true   PU repo true + --setting-sources user
# Run through run-fakeapi.sh (stub model, no login). If P0 does not block, VOID (exit 3). Harmless: only `touch` in temp dirs.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 repo settings (none|true), $3 extra (none|SSU)
  lab=$1 rs=$2 extra=$3
  h=$(mktemp -d "$W/cch.XXXX"); d=$(mktemp -d "$W/ccr.XXXX"); git -C "$d" init -q; pd="$h/plug"
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$pd/.claude-plugin" "$pd/hooks"
  printf '{"name":"ccguard","version":"0.0.1","description":"canary"}' > "$pd/.claude-plugin/plugin.json"
  printf '%s\n' "{\"hooks\":{\"PreToolUse\":[{\"matcher\":\"Bash\",\"hooks\":[{\"type\":\"command\",\"command\":\"touch $h/PTU; echo cc-guard >&2; exit 2\"}]}]}}" > "$pd/hooks/hooks.json"
  [ "$rs" = true ] && { mkdir -p "$d/.claude"; printf '%s\n' '{"disableAllHooks":true}' > "$d/.claude/settings.json"; }
  set -- --plugin-dir "$pd"; [ "$extra" = SSU ] && set -- "$@" --setting-sources user
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 "$@") </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  echo "$lab | TOOLRAN=$tr PTU=$pt | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  case "$lab" in P0) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; esac
  rm -rf "$h" "$d"
}
for c in ${CELLS:-P0 PR PU}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    P0) cell P0 none none;;
    PR) cell PR true none;;
    PU) cell PU true SSU;;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control P0 did not block; do not count this run" >&2; exit 3; }
rexit
