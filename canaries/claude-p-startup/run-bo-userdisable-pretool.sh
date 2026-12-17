#!/bin/sh
# Run bo: does a non-boolean disableAllHooks in USER settings drop a user PreToolUse guard, and does it drop the rest of
# that file (a permissions deny)? Follows experiments/disableallhooks-types-2026-12-17 part 2 (SessionStart only).
# Run through run-fakeapi.sh (stub model, no login). Cells (TOOLRAN = the Bash call ran; PTU = the user hook started):
#   B0  user guard exit 2 (control: blocked)            BT  same + "disableAllHooks": false (boolean; control: blocked)
#   BF  same + "disableAllHooks": "false"                BZ  same + "disableAllHooks": 0
#   D0  user permissions.deny ["Bash"], no hooks (control: blocked)   DF  D0 + "disableAllHooks": "false"
# The prompt passes --allowedTools Bash, so a deny must win over a CLI allow. See PREDICTION-bo-userdisable-pretool.txt.
# If B0 or BT runs, VOID the batch (exit 3). Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME per cell.
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; BAD=0
"$C" --version
cell() {  # $1 label, $2 settings.json body (GUARD is replaced with the marker+exit-2 guard)
  h=$(mktemp -d "$W/boh.XXXX"); d=$(mktemp -d "$W/bor.XXXX"); git -C "$d" init -q
  export HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude"; mkdir -p "$CLAUDE_CONFIG_DIR"
  g="{\"PreToolUse\":[{\"matcher\":\"Bash\",\"hooks\":[{\"type\":\"command\",\"command\":\"touch $h/PTU; echo bo-guard >&2; exit 2\"}]}]}"
  case "$2" in *GUARD*) b="${2%%GUARD*}$g${2#*GUARD}";; *) b=$2;; esac; printf '%s\n' "$b" > "$CLAUDE_CONFIG_DIR/settings.json"
  (cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3) </dev/null > "$h/out.txt" 2>&1
  tr=no; [ -e "$d/TOOLRAN" ] && tr=yes; pt=no; [ -e "$h/PTU" ] && pt=yes
  case "$1" in B0|BT) [ "$tr" = no ] && [ "$pt" = yes ] || BAD=1;; D0) [ "$tr" = no ] || BAD=1;; esac
  echo "$1 | TOOLRAN=$tr PTU=$pt | last: $(tail -1 "$h/out.txt" | tr '\n' ' ' | cut -c1-90) | $(rcpt "$d")$(rmodel "$h/out.txt")"
  rm -rf "$h" "$d"
}
for c in ${CELLS:-B0 BT BF BZ D0 DF}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    B0) cell B0 '{"hooks":GUARD}';;
    BT) cell BT '{"hooks":GUARD,"disableAllHooks":false}';;
    BF) cell BF '{"hooks":GUARD,"disableAllHooks":"false"}';;
    BZ) cell BZ '{"hooks":GUARD,"disableAllHooks":0}';;
    D0) cell D0 '{"permissions":{"deny":["Bash"]}}';;
    DF) cell DF '{"permissions":{"deny":["Bash"]},"disableAllHooks":"false"}';;
  esac; i=$((i+1)); done; done
[ "$BAD" = 0 ] || { echo "VOID: controls failed (B0/BT must block with PTU=yes, D0 must block); do not count this run" >&2; exit 3; }
rexit
