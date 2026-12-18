#!/bin/sh
# Run ce (drafted 12-17 22:0xZ; prediction frozen 4768b0a 12-18, run 12-18): a user-level Stop hook that gates on tests (best-practices pattern:
# exit 2, test output as the reason). Hooks doc: for Stop, "when stdout is blank and stderr contains No such file or can't open
# in any letter case, Claude Code assumes a missing script, so exit 2 is a non-blocking error." bk3 showed this for a plugin
# UserPromptSubmit hook (4/4 both versions). Question: does a failing-test message that happens to contain that text let Claude stop?
# Signals per cell: STOPS = times the Stop hook ran (2 = it blocked once, then allowed; 1 = first exit 2 did not block);
#   last = final stdout line ("done" = stopped after turn 1; "SCRIPT-END" = model was called again because the stop was blocked).
# Hook blocks only on its first run (marker), so a block cannot loop. Stub model via run-fakeapi.sh; no login. Harmless: touch in a temp dir.
# Cells:
#   S0  stderr "FAILED test_a - assert 1 == 2", stdout blank, exit 2            (control: blocks)
#   S1  stderr "FileNotFoundError: [Errno 2] No such file or directory: 'fixtures/a.json'", stdout blank, exit 2
#   S2  S1 + one line on stdout ("1 failed")                                     (heuristic needs blank stdout)
#   S3  stderr "python3: can't open file '/w/test_b.py': [Errno 2] No such file or directory", stdout blank, exit 2
#   S4  exit 0, stdout {"decision":"block","reason":"<S1 text>"}                (documented workaround)
#   S5/S6 hook = sh <missing file> (S6 + onFailure:block); S7 hook command = the missing path itself (exit 127)
#   OK  exit 0, nothing                                                          (control: stops at once)
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 body run on the hook's FIRST invocation only
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  cat > "$cfg/stop.sh" <<H
echo x >> "$cfg/STOPS"
[ -e "$cfg/BLOCKED1" ] && exit 0
touch "$cfg/BLOCKED1"
$2
H
  # $3 = hook script path override (S5/S6/S7: missing file), $4 = extra hook field (S6: onFailure), $5 = prefix (default "sh "; S7: none)
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"%s%s"%s}]}]}}' "${5-sh }" "${3:-$cfg/stop.sh}" "${4:-}" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS")
  t=no; [ -e "$d/TOOLRAN" ] && t=yes
  echo "$1 | TOOLRAN=$t STOPS=$s | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in OK S0 S1 S2 S3 S4 S5 S6 S7; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0' ;;
    S0) cell S0 'echo "FAILED test_a - assert 1 == 2" >&2; exit 2' ;;
    S1) cell S1 "echo \"FileNotFoundError: [Errno 2] No such file or directory: 'fixtures/a.json'\" >&2; exit 2" ;;
    S2) cell S2 "echo '1 failed'; echo \"FileNotFoundError: [Errno 2] No such file or directory: 'fixtures/a.json'\" >&2; exit 2" ;;
    S3) cell S3 "echo \"python3: can't open file '/w/test_b.py': [Errno 2] No such file or directory\" >&2; exit 2" ;;
    S5) cell S5 'exit 0' "$here/NO-SUCH-stop.sh" ;;
    S6) cell S6 'exit 0' "$here/NO-SUCH-stop.sh" ',"onFailure":"block"' ;;
    S7) cell S7 'exit 0' "$here/NO-SUCH-stop.sh" "" "" ;;
    S4) cell S4 "echo '{\"decision\":\"block\",\"reason\":\"FileNotFoundError: [Errno 2] No such file or directory\"}'; exit 0" ;;
  esac; i=$((i+1)); done; done
rexit
