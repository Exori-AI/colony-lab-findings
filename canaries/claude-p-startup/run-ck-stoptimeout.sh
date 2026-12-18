#!/bin/sh
# Run ck (12-18; prediction a5390dc): when a Stop-hook gate runs past its "timeout", does Claude stop anyway?
# User-level Stop hook, "timeout": 3. It logs one line to RUNS when it starts; slow cells wait 10 s, then print
# "Checks failed" on stdout and exit 2. Stub model; no login.
# Usage: run-fakeapi.sh run-ck-stoptimeout.sh <N>
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 wait seconds, $3 extra hook JSON (e.g. ,"onFailure":"block") or ""
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf 'cat >/dev/null\necho start >> "%s/RUNS"\nsleep %s\necho "Checks failed"\nexit 2\n' "$cfg" "$2" > "$cfg/h.sh"
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s/h.sh","timeout":3%s}]}]}}' "$cfg" "$3" > "$cfg/settings.json"
  t0=$(date +%s)
  (export CLAUDE_CONFIG_DIR="$cfg"
   cd "$d" && timeout 150 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 40 </dev/null >"$d/out.txt" 2>&1; echo "rc=$?" >> "$d/out.txt")
  w=$(( $(date +%s) - t0 ))
  r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS")
  echo "$1 | RUNS=$r | wall=${w}s | last: $(tail -2 "$d/out.txt" | tr '\n' ' ' | cut -c1-80) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
i=0; while [ $i -lt "$N" ]; do
  cell T0 10 ""
  cell T1 0 ""
  cell T2 10 ',"onFailure":"block"'
  i=$((i+1)); done
rexit
