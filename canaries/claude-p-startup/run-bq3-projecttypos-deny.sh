#!/bin/sh
# Run bq3: does a wrong-typed value in a repo's .claude/settings(.local).json drop that file's own denies? See PREDICTION-bq3-projecttypos-deny.txt.
# Run through run-fakeapi.sh (stub model, no login). Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 user settings body, $3 repo file name, $4 repo file body
  h=$(mktemp -d "$W/bq3h.XXXX"); d=$(mktemp -d "$W/bq3r.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR" "$d/.claude"
  printf '%s\n' "$2" > "$CLAUDE_CONFIG_DIR/settings.json"; printf '%s\n' "$4" > "$d/.claude/$3"
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3) </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes
  case "$1" in P0) [ "$tr" = no ] || BAD=1;; esac
  echo "$1 | TOOLRAN=$tr | stderr1: $(grep -m1 -o -E "[^ ]*settings[^ ]*json[^:]*: did not load|did not load|were skipped" "$h/out.txt") | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-70) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  rm -rf "$h" "$d"
}
D='"permissions":{"deny":["Bash"]}'
for c in ${CELLS:-P0 PC PL PU PE}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    P0) cell P0 '{}' settings.json "{$D}";;
    PC) cell PC '{}' settings.json "{$D,\"cleanupPeriodDays\":\"30\"}";;
    PL) cell PL '{}' settings.local.json "{$D,\"cleanupPeriodDays\":\"30\"}";;
    PU) cell PU "{$D}" settings.json '{"cleanupPeriodDays":"30"}';;
    PE) cell PE '{}' settings.json "{$D,\"env\":{\"X\":{\"a\":1}}}";;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control P0 ran Bash" >&2; exit 3; }
rexit
