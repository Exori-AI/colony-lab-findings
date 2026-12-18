#!/bin/sh
# Run cg2 (12-18; prediction f21b6cb): does onFailure:"block" work at all here? PreToolUse Bash hook (the doc's example
# event) that exits 1 or names a missing executable; TOOLRAN=no means the hook blocked the call. Then cg's Stop cells
# again (run with CLAUDE=<2.1.352> for G1/G2). Stub model via run-fakeapi.sh; no login.
# Usage: run-fakeapi.sh run-cg2-onfailure-control.sh <N> <P|G>   (P = PreToolUse cells, G = Stop cells)
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; which=${2:-P}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 event, $3 script body, $4 hook command (default: sh <script>), $5 extra hook field
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf 'echo x >> "%s/RUNS"\n[ -e "%s/ONCE" ] && exit 0\ntouch "%s/ONCE"\n%s\n' "$cfg" "$cfg" "$cfg" "$3" > "$cfg/h.sh"
  m=""; [ "$2" = PreToolUse ] && m='"matcher":"Bash",'
  printf '{"hooks":{"%s":[{%s"hooks":[{"type":"command","command":"%s"%s}]}]}}' "$2" "$m" "${4:-sh $cfg/h.sh}" "${5:-}" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg"; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS"); t=no; [ -e "$d/TOOLRAN" ] && t=yes
  echo "$1 | TOOLRAN=$t RUNS=$r | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-90) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
i=0; while [ $i -lt "$N" ]; do
  if [ "$which" = P ]; then
    cell P0 PreToolUse 'exit 1'
    cell P1 PreToolUse 'exit 1' "" ',"onFailure":"block"'
    cell P2 PreToolUse 'exit 0' "$here/NO-SUCH-hook.sh" ',"onFailure":"block"'
  else
    cell G1 Stop 'exit 0' "$here/NO-SUCH-stop.sh" ',"onFailure":"block"'
    cell G2 Stop 'echo boom >&2; exit 1' "" ',"onFailure":"block"'
  fi; i=$((i+1)); done
rexit
