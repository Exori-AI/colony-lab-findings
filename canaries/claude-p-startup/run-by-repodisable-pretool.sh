#!/bin/sh
# Run by: can a repo's committed .claude/settings.json "disableAllHooks": true switch off a PreToolUse guard (exit 2 on Bash)
# held in the user's settings (U*) or in a --settings file (S*)? settings-precedence-2026-12-17 tested SessionStart only.
# Run through run-fakeapi.sh (stub model, no login). TOOLRAN = the Bash call ran; PTU = the guard hook started.
#   U0 user guard, no repo settings (control)   UF user guard, repo false (control)   UR user guard, repo true
#   SR --settings guard, repo true
# If U0 or UF runs the tool, VOID (exit 3). Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 where the guard lives (user|flag), $3 repo settings body or ""
  where=$2 repo=$3
  h=$(mktemp -d "$W/byh.XXXX"); d=$(mktemp -d "$W/byr.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  g="{\"hooks\":{\"PreToolUse\":[{\"matcher\":\"Bash\",\"hooks\":[{\"type\":\"command\",\"command\":\"touch $h/PTU; echo by-guard >&2; exit 2\"}]}]}}"
  set --; [ "$where" = user ] && printf '%s\n' "$g" > "$CLAUDE_CONFIG_DIR/settings.json"
  [ "$where" = flag ] && { printf '%s\n' "$g" > "$h/flag.json"; set -- --settings "$h/flag.json"; }
  [ -n "$repo" ] && { mkdir -p "$d/.claude"; printf '%s\n' "$repo" > "$d/.claude/settings.json"; }
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 "$@") </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  echo "$L | TOOLRAN=$tr PTU=$pt | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  case "$L" in U0|UF) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; esac
  rm -rf "$h" "$d"
}
for c in ${CELLS:-U0 UF UR SR}; do i=0; while [ $i -lt "$N" ]; do L=$c
  case $c in
    U0) cell U0 user '';;
    UF) cell UF user '{"disableAllHooks":false}';;
    UR) cell UR user '{"disableAllHooks":true}';;
    SR) cell SR flag '{"disableAllHooks":true}';;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: controls failed (U0/UF must block with PTU=yes); do not count this run" >&2; exit 3; }
rexit
