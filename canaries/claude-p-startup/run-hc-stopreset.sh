#!/bin/sh
# Run hc: does a tool call between two blocks reset Claude Code's 8-in-a-row Stop-hook cap, as the docs say?
# The hook blocks 25 times, then lets go, so no cell can run for ever. The stand-in model follows a script per cell.
# Usage: CLAUDE=<binary> sh run-hc-stopreset.sh <N>
set -u
here=$(cd "$(dirname "$0")" && pwd); api="$here/../../tools/fakeapi/fakeapi.py"
N=${1:-2}; C=${CLAUDE:-claude}; port=${FAKEAPI_PORT:-18791}
echo "version: $("$C" --version)"
cell() {  # $1 label, $2 script kind, $3 --allowedTools value ("" = none allowed)
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  python3 - "$2" "$d" > "$cfg/script.json" <<'PY'
import json, sys
kind, d = sys.argv[1:]
tool = lambda i: {"tool": "Bash", "input": {"command": f"touch {d}/made-{i}", "description": "work"}}
done = {"text": "done"}
if kind == "never": s = [tool(0)] + [done] * 40            # one call at the start, then only "done"
elif kind == "every": s = [t for i in range(40) for t in (tool(i), done)]   # a call before every attempt to stop
elif kind == "once": s = [tool(0)] + [done] * 5 + [tool(1)] + [done] * 40   # one more call after the fifth block
print(json.dumps(s))
PY
  printf 'cat >/dev/null\necho x >> "%s/RUNS"\n[ "$(wc -l < "%s/RUNS")" -gt 25 ] && exit 0\necho "checks failed" >&2; echo "Checks failed"; exit 2\n' "$cfg" "$cfg" > "$cfg/h.sh"
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$cfg" > "$cfg/settings.json"
  python3 "$api" "$port" "$cfg/script.json" "$cfg/req.jsonl" 2>/dev/null & pid=$!
  curl -s -o /dev/null --retry 20 --retry-connrefused --retry-delay 1 "http://127.0.0.1:$port/"
  (cd "$d" && CLAUDE_CONFIG_DIR="$cfg" ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key \
   timeout 150 "$C" -p "Do the work." ${3:+--allowedTools "$3"} --max-turns 200 </dev/null >"$d/out.txt" 2>&1; echo "rc=$?" >> "$d/out.txt")
  kill "$pid"; wait "$pid" 2>/dev/null
  r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS")
  echo "$1 | RUNS=$r | files made: $(ls "$d" | grep -c '^made-') | last: $(tail -2 "$d/out.txt" | tr '\n' ' ' | cut -c1-100)"
  rm -rf "$d" "$cfg"
}
i=0; while [ $i -lt "$N" ]; do
  cell "R0 no call between blocks  " never Bash
  cell "R1 a call before every stop" every Bash
  cell "R2 one call after block 5  " once Bash
  cell "R3 as R1, calls not allowed" every ""
  i=$((i+1)); done
