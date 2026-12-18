#!/bin/sh
# Run da (12-18; prediction pushed alone first): what does OTel hook_execution_complete stdout_chars count?
# Every hook exits 0 and prints fixed stdout; one hook per cell on the named event.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/receipt.sh"
N=${1:-2}; C=${CLAUDE:-claude}
"$C" --version
cell() {  # $1 label, $2 hook event, $3 stdout text, $4 rep
  cfg=$(mktemp -d); d=$(mktemp -d); git -C "$d" init -q
  printf "printf '%%s\\\\n' '%s'\n" "$3" > "$cfg/h.sh"
  m=""; [ "$2" = PostToolUse ] && m='"matcher":"Bash",'
  printf '{"hooks":{"%s":[{%s"hooks":[{"type":"command","command":"sh %s"}]}]}}' "$2" "$m" "$cfg/h.sh" > "$cfg/settings.json"
  (export CLAUDE_CONFIG_DIR="$cfg" CLAUDE_CODE_ENABLE_TELEMETRY=1 OTEL_LOGS_EXPORTER=console OTEL_METRICS_EXPORTER=none OTEL_TRACES_EXPORTER=none OTEL_LOGS_EXPORT_INTERVAL=500; cd "$d" && timeout 120 "$C" -p "Use the Bash tool to run exactly: touch $d/TOOLRAN" --allowedTools Bash --max-turns 4 </dev/null >"$d/out.txt" 2>&1)
  sc=$(python3 -c 'import re,sys
t=open(sys.argv[1]).read(); ev=sys.argv[2]
for b in t.split("body: \"claude_code.hook_execution_complete\"")[1:]:
  a=b[:b.find("\n  },")]
  if ev not in a: continue
  m=re.search(r"stdout_chars\"?: \"?([^\",\n]*)", a); print("SC=%s" % (m.group(1) if m else "NA")); break
else: print("SC=VOID")' "$d/out.txt" "$2")
  echo "$1 | $sc | $(export CLAUDE_CONFIG_DIR="$cfg"; rcpt "$d")$(rmodel "$d/out.txt")"
  rm -rf "$d" "$cfg"
}
for c in S5 SJ U5 P5; do i=0; while [ $i -lt "$N" ]; do
  case $c in
    S5) cell S5 Stop 'hello' $i ;;
    SJ) cell SJ Stop '{"continue":true}' $i ;;
    U5) cell U5 UserPromptSubmit 'hello' $i ;;
    P5) cell P5 PostToolUse 'hello' $i ;;
  esac; i=$((i+1)); done; done
rexit
