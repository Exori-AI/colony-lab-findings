#!/bin/sh
# Run gv (18 Dec; prediction e3df9d6, PREDICTION-gv.md): user-level Stop hook, exit 2, test output on stdout only (stderr
# empty), and stdout+stderr markers. Same cell shape as run-ce-stoptest.sh (hook blocks once only); the one change is that
# fakeapi (same stub script as run-fakeapi.sh) is started per cell so each cell keeps its own requests.jsonl.
# follow-up = a request whose messages already hold >= 2 assistant messages (sent after "done", when the Stop hook fires).
# Usage: sh run-gv-stopstdout.sh <N> <rawdir>   (CLAUDE picks the binary). No login; ANTHROPIC_API_KEY is a dummy.
set -u
here=$(cd "$(dirname "$0")" && pwd); api="$here/../../tools/fakeapi/fakeapi.py"
. "$here/receipt.sh"
N=${1:-2}; raw=${2:-$here/raw-gv}; C=${CLAUDE:-claude}; port=${FAKEAPI_PORT:-18767}; TO=${CELL_TIMEOUT:-120}
mkdir -p "$raw"; "$C" --version
cell() {  # $1 label, $2 run index, $3 hook body (first run only)
  cfg=$(mktemp -d); d=$(mktemp -d); w=$(mktemp -d); git -C "$d" init -q
  echo '[{"tool":"Bash","input":{"command":"{PROMPT_CMD}","description":"canary"}},{"text":"done"}]' > "$w/script.json"
  python3 "$api" "$port" "$w/script.json" "$w/requests.jsonl" 2>"$w/srv.err" & pid=$!; sleep 1
  cat > "$cfg/stop.sh" <<H
echo x >> "$cfg/STOPS"
[ -e "$cfg/BLOCKED1" ] && exit 0
touch "$cfg/BLOCKED1"
$3
H
  printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"sh %s"}]}]}}' "$cfg/stop.sh" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg" ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key; cd "$d" && timeout "$TO" "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null
  s=0; [ -e "$cfg/STOPS" ] && s=$(wc -l < "$cfg/STOPS"); t=no; [ -e "$d/TOOLRAN" ] && t=yes
  b="$raw/$1-$2"; sed "s#$d#<TMP>#g; s#$cfg#<CFG>#g" "$d/out.txt" > "$b.out.txt"
  summ=$(python3 - "$w/requests.jsonl" "$b.followup.json" "${MO:-}" "${ME:-}" "$d" "$cfg" <<'PY'
import json, sys
log, outp, mo, me, d, cfg = sys.argv[1:7]
try: rows = [json.loads(l) for l in open(log)]
except FileNotFoundError: rows = []
fu = [r for r in rows if sum(1 for m in r["req"].get("messages", []) if m.get("role") == "assistant") >= 2]
s = json.dumps([{"n": r["n"], "path": r["path"], "messages": r["req"].get("messages", [])} for r in fu], indent=1)
open(outp, "w").write(s.replace(d, "<TMP>").replace(cfg, "<CFG>"))
blob = json.dumps([r["req"].get("messages", []) for r in fu])
last = ""
if fu:
    c = fu[0]["req"]["messages"][-1]["content"]
    last = c if isinstance(c, str) else " / ".join(b.get("text", "") or json.dumps(b.get("content", "")) for b in c if isinstance(b, dict))
    last = last.replace(d, "<TMP>").replace(cfg, "<CFG>")
f = lambda m: ("in" if m in blob else "absent") if m else "-"
print("requests %d followup %d | MARK_OUT %s MARK_ERR %s | followup last user: %s" % (len(rows), len(fu), f(mo), f(me), json.dumps(last)[:400]))
PY
)
  echo "$1 | TOOLRAN=$t STOPS=$s | $summ | last: $(tail -1 "$d/out.txt" | tr '\n' ' ' | cut -c1-60) | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg" "$w"
}
for c in OK S0 gv1 gv2; do i=1; while [ $i -le "$N" ]; do
  MO="MARK_OUT_$(od -An -tx1 -N4 /dev/urandom | tr -d ' \n')"; ME="MARK_ERR_$(od -An -tx1 -N4 /dev/urandom | tr -d ' \n')"
  case $c in
    OK)  MO= ME= cell OK $i 'exit 0' ;;
    S0)  MO= ME= cell S0 $i 'echo "FAILED test_a - assert 1 == 2" >&2; exit 2' ;;
    gv1) ME= cell gv1 $i "echo '$MO 1 failed'; exit 2" ;;
    gv2) cell gv2 $i "echo '$MO 1 failed'; echo '$ME hook problem' >&2; exit 2" ;;
  esac; i=$((i+1)); done; done
rexit
