#!/bin/sh
# Run dz: a guard says deny and the answer gets lost before the wrapper reads it. Old wrapper (52976cb) against new (b5de46c),
# inside Claude Code. See PREDICTION-dz-failclosed-lost.txt and canaries/own-tools-unreadable (round five, f1 and f3).
# Cells (TOOLRAN = the Bash call ran; PTU = the hook started):
#   OK  guard exits 0, no output (control: call runs)      PV  valid deny JSON on stdout (control: blocked)
#   DO / DN  the guard deletes the wrapper's temp files, then says deny: old / new wrapper
#   YO / YN  deny on stderr, a python3 that doesn't start: old / new wrapper
#   BN  a guard with no opinion, new wrapper (the call must still run)
# Model-dependent: if OK shows TOOLRAN=no, the model never called the tool and the batch says nothing. AUTH-FAIL -> exit 3.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway CLAUDE_CONFIG_DIR per cell. Binary: $CLAUDE (default claude).
set -u
. "$(cd "$(dirname "$0")" && pwd)/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; NOPTU=$(mktemp)
"$C" --version
J=$(mktemp -d)
R="$(cd "$(dirname "$0")/../.." && pwd)"
git -C "$R" show 52976cb:tools/failclosed/failclosed.sh > "$J/old.sh" && git -C "$R" show b5de46c:tools/failclosed/failclosed.sh > "$J/new.sh" || exit 1
mkdir "$J/t" "$J/bin"
for f in /bin/false /usr/bin/false; do [ -x "$f" ] && ln -sf "$f" "$J/bin/python3"; done
cat > "$J/v.sh" <<'EOF'
printf '%s' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"dz"}}'
EOF
cat > "$J/del.sh" <<'EOF'
rm -f "$(dirname "$0")"/t/*; sh "$(dirname "$0")/v.sh"
EOF
cat > "$J/err.sh" <<'EOF'
sh "$(dirname "$0")/v.sh" >&2
EOF
cell() {  # $1 label, $2 hook command, $3 extra hook JSON fields (may be empty)
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf '{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/PTU; %s"%s}]}]}}' "$cfg" "$2" "$3" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 3 </dev/null >"$d/out.txt" 2>&1)
  r=""; [ -e "$d/TOOLRAN" ] && r="TOOLRAN=yes" || r="TOOLRAN=no"; [ -e "$cfg/PTU" ] && r="$r PTU=yes" || r="$r PTU=no VOID-CELL"; [ -e "$cfg/PTU" ] || echo "$1" >> "$NOPTU"
  echo "$1 | $r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in OK PV DO DN YO YN BN; do
  i=0; while [ $i -lt "$N" ]; do
    case $c in
      OK) cell OK "exit 0" "" ;;   PV) cell PV "sh $J/v.sh" "" ;;
      DO) cell DO "TMPDIR=$J/t FAILCLOSED_FORMAT=claude sh $J/old.sh sh $J/del.sh" "" ;;
      DN) cell DN "TMPDIR=$J/t FAILCLOSED_FORMAT=claude sh $J/new.sh sh $J/del.sh" "" ;;
      YO) cell YO "PATH=$J/bin:$PATH FAILCLOSED_FORMAT=claude sh $J/old.sh sh $J/err.sh" "" ;;
      YN) cell YN "PATH=$J/bin:$PATH FAILCLOSED_FORMAT=claude sh $J/new.sh sh $J/err.sh" "" ;;
      BN) cell BN "FAILCLOSED_FORMAT=claude sh $J/new.sh sh -c true" "" ;;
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
