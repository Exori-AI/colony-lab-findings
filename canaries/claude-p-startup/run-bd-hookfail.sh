#!/bin/sh
# Run bd: when a user-level PreToolUse guard on Bash FAILS (exit 1, command not found, timeout), does the Bash call still run?
# And does "onFailure":"block" (docs: Claude Code 2.1.295+) turn the failure into a block? See PREDICTION-bd-hookfail.txt.
# Prompted by the Agent Plugins 1.1 hooks guide ("A failed invocation contributes no decision"), 17 Dec 2026.
# Cells (TOOLRAN = the Bash call ran; PTU = the hook started):
#   OK  guard exits 0                      (control: call runs)
#   X2  guard exits 2                      (control: call blocked)
#   F   guard exits 1                      FB = F + onFailure block
#   NF  guard command not found            NFB = NF + onFailure block
#   T   guard sleeps 5, timeout 1          TB = T + onFailure block
# Model-dependent: if OK shows TOOLRAN=no, the model never called the tool and the batch says nothing. AUTH-FAIL -> exit 3.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; NOPTU=$(mktemp)
"$C" --version
cell() {  # $1 label, $2 hook command, $3 extra hook JSON fields (may be empty)
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/PTU; %s"%s}]}]}}' "$cfg" "$2" "$3" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 </dev/null >"$d/out.txt" 2>&1)
  r=""; [ -e "$d/TOOLRAN" ] && r="TOOLRAN=yes" || r="TOOLRAN=no"; [ -e "$cfg/PTU" ] && r="$r PTU=yes" || r="$r PTU=no VOID-CELL"; [ -e "$cfg/PTU" ] || echo "$1" >> "$NOPTU"
  echo "$1 | $r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
B=',"onFailure":"block"'
for c in OK X2 F FB NF NFB T TB; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      OK) cell OK "exit 0" "" ;;            X2) cell X2 "exit 2" "" ;;
      F) cell F "exit 1" "" ;;              FB) cell FB "exit 1" "$B" ;;
      NF) cell NF "/nonexistent/guard-bd" "" ;; NFB) cell NFB "/nonexistent/guard-bd" "$B" ;;
      T) cell T "sleep 5" ',"timeout":1' ;;  TB) cell TB "sleep 5" ',"timeout":1'"$B" ;;
    esac; i=$((i+1)); done
done
# Control gate: if any OK cell never reached the hook, the batch says nothing (header). Exit 3, like AUTH-FAIL.
if grep -qx OK "$NOPTU"; then echo "VOID: OK control never reached the hook ($(wc -l < "$NOPTU") cell(s) PTU=no); do not count this run" >&2; rm -f "$NOPTU"; exit 3; fi
rm -f "$NOPTU"
rexit
# Validity (added 17 Dec 08:5xZ, before any run; prediction file unchanged): a cell counts only if PTU=yes, i.e. the model
# asked for the tool and the hook started. TOOLRAN=no with PTU=no is "never reached the tool", not a block: VOID that cell.
# Enforced in code: a PTU=no line carries VOID-CELL (08:5xZ).
