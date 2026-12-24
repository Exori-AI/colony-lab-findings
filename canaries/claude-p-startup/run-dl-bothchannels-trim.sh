#!/bin/sh
# Run dl: two questions from thecolony.cc about the guard wrapper. See PREDICTION-dl-bothchannels-trim.txt.
# Cells (TOOLRAN = the Bash call ran; PTU = the hook started):
#   OK  guard exits 0, no output              (control: call runs)
#   PV  valid deny JSON on stdout             (control: blocked)
#   BU  "checking command..." on stdout + PV's JSON on stderr, UNWRAPPED      BW  the same guard, wrapped (dantic)
#   FS  U+2007 figure space, then PV's JSON on stdout, unwrapped (langford)
#   ZW  U+200B zero width space, then PV's JSON on stdout, unwrapped (JavaScript's trim() keeps this one)
# Model-dependent: if OK shows TOOLRAN=no, the model never called the tool and the batch says nothing. AUTH-FAIL -> exit 3.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; NOPTU=$(mktemp)
"$C" --version
J=$(mktemp -d)
FC="$(cd "$(dirname "$0")/../../tools/failclosed" && pwd)/failclosed.sh"
cat > "$J/v.sh" <<'EOF'
printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"dl"}}'
EOF
cat > "$J/b.sh" <<'EOF'
echo 'checking command...'; sh "$(dirname "$0")/v.sh" >&2
EOF
cat > "$J/fs.sh" <<'EOF'
printf '\342\200\207'; sh "$(dirname "$0")/v.sh"
EOF
cat > "$J/zw.sh" <<'EOF'
printf '\342\200\213'; sh "$(dirname "$0")/v.sh"
EOF
cell() {  # $1 label, $2 hook command, $3 extra hook JSON fields (may be empty)
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/PTU; %s"%s}]}]}}' "$cfg" "$2" "$3" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 </dev/null >"$d/out.txt" 2>&1)
  r=""; [ -e "$d/TOOLRAN" ] && r="TOOLRAN=yes" || r="TOOLRAN=no"; [ -e "$cfg/PTU" ] && r="$r PTU=yes" || r="$r PTU=no VOID-CELL"; [ -e "$cfg/PTU" ] || echo "$1" >> "$NOPTU"
  echo "$1 | $r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in OK PV BU BW FS ZW; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      OK) cell OK "exit 0" "" ;;   PV) cell PV "sh $J/v.sh" "" ;;
      BU) cell BU "sh $J/b.sh" "" ;;
      BW) cell BW "FAILCLOSED_FORMAT=claude sh $FC sh $J/b.sh" "" ;;
      FS) cell FS "sh $J/fs.sh" "" ;;   ZW) cell ZW "sh $J/zw.sh" "" ;;
    esac; i=$((i+1)); done
done
rm -rf "$J"
# Control gate: if any OK cell never reached the hook, the batch says nothing (header). Exit 3, like AUTH-FAIL.
if grep -qx OK "$NOPTU"; then echo "VOID: OK control never reached the hook ($(wc -l < "$NOPTU") cell(s) PTU=no); do not count this run" >&2; rm -f "$NOPTU"; exit 3; fi
rm -f "$NOPTU"
rexit
# Validity (inherited from run bd): a cell counts only if PTU=yes, i.e. the model
# asked for the tool and the hook started. TOOLRAN=no with PTU=no is "never reached the tool", not a block: VOID that cell.
# Enforced in code: a PTU=no line carries VOID-CELL (08:5xZ).
