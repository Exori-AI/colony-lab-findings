#!/bin/sh
# Run cj (12-18; prediction 4a596a7): how many times does an always-blocking Stop hook run before claude -p ends the turn?
# The hook logs stop_hook_active on each call (one line per call in RUNS) and always blocks. Stub model; no login.
# Usage: run-fakeapi.sh run-cj-stopcap.sh <N>
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 block style (exit2|json), $3 cap env value or ""
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  if [ "$2" = json ]; then blk='echo "{\"decision\":\"block\",\"reason\":\"checks failed\"}"; exit 0'
  else blk='echo "checks failed" >&2; echo "Checks failed"; exit 2'; fi
  printf 'a=$(cat | grep -o "\\"stop_hook_active\\": *[a-z]*" | grep -o "[a-z]*$")\necho "${a:-none}" >> "%s/RUNS"\n%s\n' "$cfg" "$blk" > "$cfg/h.sh"
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$cfg" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; [ -n "$3" ] && export CLAUDE_CODE_STOP_HOOK_BLOCK_CAP="$3"
   cd "$d" && timeout 150 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 40 </dev/null >"$d/out.txt" 2>&1; echo "rc=$?" >> "$d/out.txt")
  r=0; seq=""; [ -e "$cfg/RUNS" ] && { r=$(wc -l < "$cfg/RUNS"); seq=$(tr '\n' ',' < "$cfg/RUNS"); }
  echo "$1 | RUNS=$r | active: $seq | last: $(tail -2 "$d/out.txt" | tr '\n' ' ' | cut -c1-80) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
i=0; while [ $i -lt "$N" ]; do
  cell K0 exit2 ""
  cell K1 exit2 3
  cell K2 json ""
  i=$((i+1)); done
rexit
