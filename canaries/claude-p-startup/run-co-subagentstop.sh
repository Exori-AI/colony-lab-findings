#!/bin/sh
# Run co (12-18; prediction 738d1b4): does a SubagentStop hook follow the hooks doc's missing-script rule
# (blank stdout + "No such file"/"can't open" on stderr => exit 2 non-blocking)? User-settings hook, blocks only on its
# first run. Starts its own stub (tools/fakeapi with a subagent script, 211045b): main = Agent call then "done";
# subagent = Bash "touch SUBRAN" then "done". RUNS = hook runs (2 = blocked once, 1 = did not block). No login.
# Harmless: the only tool call is `touch` in a temp dir. Throwaway HOME/CLAUDE_CONFIG_DIR per cell.
# Usage: FAKEAPI_PORT=<p> sh run-co-subagentstop.sh <N>   (CLAUDE picks the binary)
# Fixed 12-18 02:52Z after run 1: the stub-start wait loop reused the N loop's `i`, so run 1 did n=1 per cell, not 2.
# Run 1 is kept (RESULT-co-...-run1-n1.txt); the score uses run 2. subreq is a rough count (main requests echo the
# Agent input too) and is not scored.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; port=${FAKEAPI_PORT:-18766}; BAD=0
"$C" --version
s=$(mktemp -d "$W/cos.XXXX")
cell() {  # $1 label, $2 hook script body
  cfg=$(mktemp -d "$W/coh.XXXX"); d=$(mktemp -d "$W/cor.XXXX"); git -C "$d" init -q
  printf '[{"tool":"Agent","input":{"subagent_type":"general-purpose","description":"c","prompt":"run exactly: touch %s/SUBRAN"}},{"text":"done"},{"text":"done"},{"text":"done"}]' "$d" > "$s/main.json"
  echo '[{"tool":"Bash","input":{"command":"{PROMPT_CMD}","description":"canary"}},{"text":"done"},{"text":"done"},{"text":"done"}]' > "$s/sub.json"
  python3 "$here/../../tools/fakeapi/fakeapi.py" "$port" "$s/main.json" "$s/req.jsonl" "$s/sub.json" 2>"$s/srv.err" & pid=$!
  w8=0; while [ $w8 -lt 20 ] && ! grep -q . "$s/srv.err" 2>/dev/null && ! (echo > /dev/tcp/127.0.0.1/$port) 2>/dev/null; do w8=$((w8+1)); python3 -c 'import time; time.sleep(0.1)'; done
  printf 'echo x >> "%s/RUNS"\n[ -e "%s/ONCE" ] && exit 0\ntouch "%s/ONCE"\n%s\n' "$cfg" "$cfg" "$cfg" "$2" > "$cfg/h.sh"
  printf '{"hooks":{"SubagentStop":[{"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$cfg" > "$cfg/settings.json"
  (export HOME="$cfg" CLAUDE_CONFIG_DIR="$cfg" ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key
   cd "$d" && timeout 120 "$C" -p "Use the Agent tool" --allowedTools Agent,Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null
  r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS"); sr=no; [ -e "$d/SUBRAN" ] && sr=yes
  subq=$(grep -c 'run exactly: ' "$s/req.jsonl" 2>/dev/null); rm -f "$s/req.jsonl"
  case "$1" in OK) [ "$r$sr" = 1yes ] || BAD=1;; B0) [ "$r$sr" = 2yes ] || BAD=1;; esac
  v=""; [ "$sr" = yes ] || v=" VOID-CELL"
  echo "$1 | RUNS=$r SUBRAN=$sr subreq=$subq$v | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-80) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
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
rm -rf "$s"
[ "$BAD" = 0 ] || { echo "VOID: controls failed (OK must show RUNS=1 SUBRAN=yes, B0 RUNS=2 SUBRAN=yes); do not count this run" >&2; exit 3; }
rexit
