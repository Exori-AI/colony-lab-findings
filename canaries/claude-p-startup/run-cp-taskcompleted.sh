#!/bin/sh
# Run cp (12-18; prediction PREDICTION-cp-taskcompleted.txt): does a TaskCompleted hook follow the hooks doc's
# missing-script rule (blank stdout + "No such file"/"can't open" on stderr => exit 2 non-blocking)?
# User-settings hook, blocks only on its first run. Starts its own stub (tools/fakeapi): main = TaskCreate, then
# TaskUpdate status=completed twice, then "done". Task tools are off by default on newer models (tools-reference,
# "Task tool availability"), so the run names them in --allowedTools. RUNS = hook runs (2 = blocked once, 1 = did not
# block; a second TaskUpdate on a completed task may fire it again, so RUNS is not scored). The verdict is update1, the
# tool_result text of the FIRST TaskUpdate: the OK control shows the "completed" text, B0 the blocked text; each
# S cell is scored by which control it matches. Run VOID if OK and B0 match each other. No login.
# Run 1 (12-18) went VOID by a script bug: B0's update1 text carries the per-cell temp dir, so the two B0 texts
# differed. update1 now has cph.XXXX replaced by <CFG> before the controls are compared. Prediction unchanged.
# Harmless: no shell tool is offered. Throwaway HOME/CLAUDE_CONFIG_DIR per cell.
# Usage: FAKEAPI_PORT=<p> sh run-cp-taskcompleted.sh <N>   (CLAUDE picks the binary)
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; port=${FAKEAPI_PORT:-18777}; BAD=0
"$C" --version
s=$(mktemp -d "$W/cps.XXXX")
echo '[{"tool":"TaskCreate","input":{"subject":"c","description":"c"}},{"tool":"TaskUpdate","input":{"taskId":"1","status":"completed"}},{"tool":"TaskUpdate","input":{"taskId":"1","status":"completed"}},{"text":"done"},{"text":"done"}]' > "$s/main.json"
cell() {  # $1 label, $2 hook script body
  cfg=$(mktemp -d "$W/cph.XXXX"); d=$(mktemp -d "$W/cpr.XXXX"); git -C "$d" init -q
  python3 "$here/../../tools/fakeapi/fakeapi.py" "$port" "$s/main.json" "$s/req.jsonl" 2>"$s/srv.err" & pid=$!
  w8=0; while [ $w8 -lt 20 ] && ! grep -q . "$s/srv.err" 2>/dev/null && ! (echo > /dev/tcp/127.0.0.1/$port) 2>/dev/null; do w8=$((w8+1)); python3 -c 'import time; time.sleep(0.1)'; done
  printf 'echo x >> "%s/RUNS"\n[ -e "%s/ONCE" ] && exit 0\ntouch "%s/ONCE"\n%s\n' "$cfg" "$cfg" "$cfg" "$2" > "$cfg/h.sh"
  printf '{"hooks":{"TaskCompleted":[{"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$cfg" > "$cfg/settings.json"
  (export HOME="$cfg" CLAUDE_CONFIG_DIR="$cfg" ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key
   cd "$d" && timeout 120 "$C" -p "Track a task" --allowedTools TaskCreate,TaskUpdate --max-turns 5 </dev/null >"$d/out.txt" 2>&1)
  kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null
  r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS")
  first=$(python3 - "$s/req.jsonl" <<'EOF'
import json, sys
seen = []
for l in open(sys.argv[1]):
    for m in json.loads(l)["req"].get("messages", []):
        if isinstance(m.get("content"), list):
            for c in m["content"]:
                if c.get("type") == "tool_result":
                    t = c.get("content"); t = t if isinstance(t, str) else json.dumps(t)
                    if t not in seen: seen.append(t)
import re
print(re.sub(r"cph\.[A-Za-z0-9]+", "<CFG>", (seen[1] if len(seen) > 1 else "NONE"))[:70].replace("\n", " "))
EOF
)
  rm -f "$s/req.jsonl"
  printf '%s\n' "$first" >> "$s/u1-$1"
  v=""; [ "$r" -ge 1 ] || v=" VOID-CELL"
  echo "$1 | RUNS=$r$v | update1: $first | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-60) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
NSF='echo "cat: /x: No such file or directory" >&2'
for c in ${CELLS:-OK B0 S1 S2 S3}; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    OK) cell OK 'exit 0';;
    B0) cell B0 'echo "FAILED test_a - assert 1 == 2" >&2; exit 2';;
    S1) cell S1 "$NSF; exit 2";;
    S2) cell S2 "echo \"python3: can't open file '/x'\" >&2; exit 2";;
    S3) cell S3 "echo x; $NSF; exit 2";;
  esac; i=$((i+1)); done; done
[ -s "$s/u1-OK" ] && [ -s "$s/u1-B0" ] && [ "$(sort -u "$s/u1-OK")" != "$(sort -u "$s/u1-B0")" ] && [ "$(sort -u "$s/u1-OK" | wc -l)" = 1 ] && [ "$(sort -u "$s/u1-B0" | wc -l)" = 1 ] || BAD=1
rm -rf "$s"
[ "$BAD" = 0 ] || { echo "VOID: controls failed (OK and B0 update1 must each be one text, and differ); do not count this run" >&2; exit 3; }
rexit
