#!/bin/sh
# Run ch (12-18; prediction a5b0260): is the hooks doc's "missing script" rule (blank stdout + "No such file"/"can't open"
# on stderr => exit 2 non-blocking) limited to the events it names? User-level PreToolUse Bash guard and user-level
# UserPromptSubmit hook, exit 2 with that text on stderr. TOOLRAN=no means the hook blocked. Stub model; no login.
# Usage: run-fakeapi.sh run-ch-missingrule-scope.sh <N>
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 event, $3 script body
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf 'echo x >> "%s/RUNS"\n[ -e "%s/ONCE" ] && exit 0\ntouch "%s/ONCE"\n%s\n' "$cfg" "$cfg" "$cfg" "$3" > "$cfg/h.sh"
  m=""; [ "$2" = PreToolUse ] && m='"matcher":"Bash",'
  printf '{"hooks":{"%s":[{%s"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$2" "$m" "$cfg" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS"); t=no; [ -e "$d/TOOLRAN" ] && t=yes
  echo "$1 | TOOLRAN=$t RUNS=$r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
i=0; while [ $i -lt "$N" ]; do
  cell Q0 PreToolUse 'echo "blocked by guard" >&2; exit 2'
  cell Q1 PreToolUse 'echo "cat: /x: No such file or directory" >&2; exit 2'
  cell Q2 PreToolUse "echo \"python3: can't open file '/x'\" >&2; exit 2"
  cell Q3 UserPromptSubmit 'echo "No such file or directory" >&2; exit 2'
  cell Q4 UserPromptSubmit 'echo "prompt rejected" >&2; exit 2'
  i=$((i+1)); done
rexit
