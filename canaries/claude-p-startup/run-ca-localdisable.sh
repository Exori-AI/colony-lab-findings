#!/bin/sh
# Run ca: does "disableAllHooks": true in a repo's .claude/settings.local.json switch off a user PreToolUse guard (exit 2 on Bash),
# and does --setting-sources user,project keep it out? See PREDICTION-ca-localdisable.txt. Stub model via run-fakeapi.sh.
#   U0 user guard, no repo settings (control: must block; added after the freeze, not scored)
#   LC repo settings.local.json true   LP same + --setting-sources user,project   PP repo settings.json true + --setting-sources user,project
# If U0 does not block, VOID (exit 3). Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 repo file (none|settings.json|settings.local.json), $3 extra flags (one word each)
  where=user rf=$2 extra=$3
  h=$(mktemp -d "$W/cah.XXXX"); d=$(mktemp -d "$W/car.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  g="{\"hooks\":{\"PreToolUse\":[{\"matcher\":\"Bash\",\"hooks\":[{\"type\":\"command\",\"command\":\"touch $h/PTU; echo ca-guard >&2; exit 2\"}]}]}}"
  set --; [ "$where" = user ] && printf '%s\n' "$g" > "$CLAUDE_CONFIG_DIR/settings.json"
  [ "$where" = flag ] && { printf '%s\n' "$g" > "$h/flag.json"; set -- --settings "$h/flag.json"; }
  case "$extra" in UP) set -- "$@" --setting-sources user,project;; esac
  [ "$rf" != none ] && { mkdir -p "$d/.claude"; printf '%s\n' '{"disableAllHooks":true}' > "$d/.claude/$rf"; }
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 "$@") </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  echo "$L | TOOLRAN=$tr PTU=$pt | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  case "$L" in U0) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; esac
  rm -rf "$h" "$d"
}
for c in ${CELLS:-U0 LC LP PP}; do i=0; while [ $i -lt "$N" ]; do L=$c
  case $c in
    U0) cell U0 none '';;
    LC) cell LC settings.local.json '';;
    LP) cell LP settings.local.json UP;;
    PP) cell PP settings.json UP;;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control U0 did not block; do not count this run" >&2; exit 3; }
rexit
