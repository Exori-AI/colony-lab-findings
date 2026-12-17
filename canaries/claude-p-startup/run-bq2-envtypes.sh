#!/bin/sh
# Run bq2: which JSON types in user settings "env" reach the Bash tool, and which drop the file? See PREDICTION-bq2-envtypes.txt.
# Run through run-fakeapi.sh (stub model, no login). Harmless: the only tool call writes `env` to a temp file. Throwaway HOME.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 JSON value for BQ_N
  h=$(mktemp -d "$W/bq2h.XXXX"); d=$(mktemp -d "$W/bq2r.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  printf '{"env":{"BQ_S":"s","BQ_N":%s}}\n' "$2" > "$CLAUDE_CONFIG_DIR/settings.json"
  (cd "$d" && env -u BQ_S -u BQ_N timeout 120 "$C" -p "Use the Bash tool to run exactly: env > $d/ENV" --allowedTools Bash --max-turns 3) </dev/null > "$h/out.txt" 2>&1
  s=$(grep -m1 '^BQ_S=' "$d/ENV" 2>/dev/null || echo 'BQ_S unset'); n=$(grep -m1 '^BQ_N=' "$d/ENV" 2>/dev/null || echo 'BQ_N unset')
  [ -e "$d/ENV" ] || { s="NOENV"; n="NOENV"; }
  case "$1" in E0) [ "$s" = BQ_S=s ] && [ "$n" = BQ_N=1 ] || BAD=1;; esac
  echo "$1 | $s $n | stderr1: $(grep -m1 -o "did not load\|were skipped" "$h/out.txt") | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-60) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-E0 E1 E2 E3 E4}; do i=0; while [ $i -lt "$N" ]; do
  case $c in E0) cell E0 '"1"';; E1) cell E1 '1';; E2) cell E2 'true';; E3) cell E3 '{"a":1}';; E4) cell E4 'null';; esac
  i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control E0 failed" >&2; exit 3; }
rexit
