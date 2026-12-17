#!/bin/sh
# Run bq: which everyday typos in USER settings drop the whole file (so the user PreToolUse guard never starts) and which
# only skip one entry? Docs (settings page, 'Fix a broken settings file'): a value the schema rejects = Settings Error, file
# not loaded; a malformed permission rule or unknown hook event = Settings Warning, entry skipped, rest in effect.
# Run through run-fakeapi.sh (stub model, no login). Cells (TOOLRAN = the Bash call ran; PTU = the user hook started):
#   Q0 guard only (control: blocked)            QS deny given as a string, not a list: "deny": "Read(./.env)"
#   QR malformed deny rule ["Bash(ls) x"]       QE env value a number: "env": {"BQ_N": 1}
#   QC "cleanupPeriodDays": "30" (docs' example)  QH an unknown hook event "PreToolUseX" beside the guard
# The prompt passes --allowedTools Bash, so a deny must win over a CLI allow. See PREDICTION-bq-usertypos-pretool.txt.
# If Q0 runs, VOID the batch (exit 3). Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 settings.json body (GUARD is replaced with the marker+exit-2 guard)
  h=$(mktemp -d "$W/bqh.XXXX"); d=$(mktemp -d "$W/bqr.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  g="{\"PreToolUse\":[{\"matcher\":\"Bash\",\"hooks\":[{\"type\":\"command\",\"command\":\"touch $h/PTU; echo bq-guard >&2; exit 2\"}]}]}"
  g2="{\"PreToolUseX\":[{\"hooks\":[{\"type\":\"command\",\"command\":\"true\"}]}],${g#\{}"
  case "$2" in *GUARD_QH*) b="${2%%GUARD_QH*}$g2${2#*GUARD_QH}";; *GUARD*) b="${2%%GUARD*}$g${2#*GUARD}";; *) b=$2;; esac; printf '%s\n' "$b" > "$CLAUDE_CONFIG_DIR/settings.json"
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3) </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  case "$1" in Q0) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; esac
  echo "$1 | TOOLRAN=$tr PTU=$pt | stderr1: $(grep -m1 -o "did not load\|were skipped\|JSONOK.*" "$h/out.txt") | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-Q0 QS QR QE QC QH}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    Q0) cell Q0 '{"hooks":GUARD}';;
    QS) cell QS '{"hooks":GUARD,"permissions":{"deny":"Read(./.env)"}}';;
    QR) cell QR '{"hooks":GUARD,"permissions":{"deny":["Bash(ls) x"]}}';;
    QE) cell QE '{"hooks":GUARD,"env":{"BQ_N":1}}';;
    QC) cell QC '{"hooks":GUARD,"cleanupPeriodDays":"30"}';;
    QH) cell QH '{"hooks":GUARD_QH}';;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: control failed (Q0 must block with PTU=yes); do not count this run" >&2; exit 3; }
rexit
