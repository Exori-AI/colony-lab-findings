#!/bin/sh
# Probe hb0 (12-19, UNSCORED design probe for drafts/cell-handback-1219): can -p --permission-mode auto run against
# tools/fakeapi at all? Reads req.jsonl for (a) SubagentHandback in any request's tools list, (b) requests that look
# like the auto-mode classifier (no Agent/Bash tools, or a system text naming a classifier). SubagentStop hook exits 0,
# so this touches no scored outcome. No stub-start wait (host sleep guard): the CLI's own connection retry covers it,
# and out.txt is checked for a connection error. Harmless: only tool is `touch` in a temp dir. No login.
set -u
here=$(cd "$(dirname "$0")" && pwd)
C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; port=${FAKEAPI_PORT:-18771}
"$C" --version
s=$(mktemp -d "$W/hbs.XXXX"); cfg=$(mktemp -d "$W/hbh.XXXX"); d=$(mktemp -d "$W/hbr.XXXX"); git -C "$d" init -q
printf '[{"tool":"Agent","input":{"subagent_type":"general-purpose","description":"c","prompt":"run exactly: touch %s/SUBRAN"}},{"text":"done"},{"text":"done"},{"text":"done"}]' "$d" > "$s/main.json"
DEFSUB='[{"tool":"Bash","input":{"command":"{PROMPT_CMD}","description":"canary"}},{"text":"done"},{"text":"done"},{"text":"done"}]'
printf '%s' "${SUBJSON:-$DEFSUB}" > "$s/sub.json"
python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "$s/sub.json" || { echo "bad SUBJSON" >&2; exit 2; }
python3 "$here/../../tools/fakeapi/fakeapi.py" "$port" "$s/main.json" "$s/req.jsonl" "$s/sub.json" 2>"$s/srv.err" & pid=$!
printf 'cat >> "%s/HOOKLOG"; echo >> "%s/HOOKLOG"; echo x >> "%s/RUNS"\n%s\n' "$cfg" "$cfg" "$cfg" "${HOOKBODY:-exit 0}" > "$cfg/h.sh"
printf '{"hooks":{"SubagentStop":[{"hooks":[{"type":"command","command":"sh %s/h.sh"}]}]}}' "$cfg" > "$cfg/settings.json"
(export HOME="$cfg" CLAUDE_CONFIG_DIR="$cfg" ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key
 cd "$d" && timeout 90 "$C" -p "Use the Agent tool" --permission-mode "${PMODE:-auto}" --max-turns 4 </dev/null >"$d/out.txt" 2>&1); ec=$?
kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null
r=0; [ -e "$cfg/RUNS" ] && r=$(wc -l < "$cfg/RUNS"); sr=no; [ -e "$d/SUBRAN" ] && sr=yes
echo "exit=$ec RUNS=$r SUBRAN=$sr reqs=$(wc -l < "$s/req.jsonl" 2>/dev/null)"
echo "out: $(tr '\n' ' ' < "$d/out.txt" | cut -c1-700)"
python3 - "$s/req.jsonl" <<'PY'
import json,sys
for i,l in enumerate(open(sys.argv[1])):
    r=json.loads(l); tools=[t.get("name") for t in r.get("tools",[]) or []]
    sysm=r.get("system"); st=sysm if isinstance(sysm,str) else " ".join(b.get("text","") for b in (sysm or []) if isinstance(b,dict))
    na=sum(1 for m in r.get("messages",[]) if m.get("role")=="assistant")
    print(i, "asst=%d"%na, "ntools=%d"%len(tools), "Handback" if "SubagentHandback" in tools else "-",
          "classifier?" if ("classif" in st.lower() or not tools) else "", "sys:", st[:90].replace("\n"," "))
PY
cp "$s/req.jsonl" "${KEEP:-/dev/null}" 2>/dev/null; cp "$cfg/HOOKLOG" "${KEEP:-/dev/null}.hooks" 2>/dev/null; rm -rf "$d" "$cfg" "$s"
