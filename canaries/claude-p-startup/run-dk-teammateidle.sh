#!/bin/sh
# Run dk: TeammateIdle hook under agent teams (interactive; -p never spawns teammates). See PREDICTION-dk-teammateidle.txt.
# Stub model, harmless (the teammate runs nothing). Unsets 5 vars a parent Claude Code session passes down (MESSAGING_SOCKET/TOKEN, CLAUDECODE, CHILD_SESSION, SESSION_ID); others (ENTRYPOINT, EXECPATH, CLAUDE_PID...) stay.
set -u; W=${WORK:-/var/tmp}; FA=$(cd "$(dirname "$0")/../../tools/fakeapi" && pwd)/fakeapi.py; claude --version
K=fakekey-0123456789abcdefghij; port=18930
for C in ${CELLS:-A B C D}; do for i in 1 2; do
  port=$((port+1)); t=$(mktemp -d "$W/dk.XXXX"); mkdir -p "$t/h/.claude" "$t/d/.claude"; d=$(cd "$t/d" && pwd -P)
  echo '[{"tool":"Agent","input":{"name":"t1","description":"dk","prompt":"run exactly: true","subagent_type":"general-purpose"}},{"text":"lead done"}]' > "$t/lead.json"
  echo '[{"text":"teammate done"}]' > "$t/sub.json"
  cat > "$t/hook.sh" <<H
n=\$(cat "$t/RUNS" 2>/dev/null | wc -l); echo idle >> "$t/RUNS"; [ "\$n" -ge 1 ] && exit 0
case $C in A) exit 0;; B) echo "keep going" >&2; exit 2;; C) echo "FAIL: can't open fixtures/db.json" >&2; exit 2;;
  D) echo x; echo "FAIL: can't open fixtures/db.json" >&2; exit 2;; esac
H
  printf '{"apiKeyHelper":"echo %s","hooks":{"TeammateIdle":[{"hooks":[{"type":"command","command":"sh %s/hook.sh"}]}]}}' "$K" "$t" > "$t/d/.claude/settings.json"
  for f in "$t/h/.claude.json" "$t/h/.claude/.claude.json"; do printf '{"hasCompletedOnboarding":true,"theme":"dark","customApiKeyResponses":{"approved":["%s"],"rejected":[]},"projects":{"%s":{"hasTrustDialogAccepted":true}}}' "${K#????????}" "$d" > "$f"; done
  python3 "$FA" $port "$t/lead.json" "$t/log.jsonl" "$t/sub.json" & fp=$!; sleep 1
  (cd "$d" && env -u CLAUDE_CODE_MESSAGING_SOCKET -u CLAUDE_CODE_MESSAGING_TOKEN -u CLAUDECODE -u CLAUDE_CODE_CHILD_SESSION -u CLAUDE_CODE_SESSION_ID -u ANTHROPIC_API_KEY \
    HOME="$t/h" CLAUDE_CONFIG_DIR="$t/h/.claude" CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 ANTHROPIC_BASE_URL=http://127.0.0.1:$port TERM=xterm-256color \
    timeout -s KILL 30 script -qfc "stty cols 220 rows 50; claude --permission-mode default 'start the team'" "$t/s.raw") </dev/null >/dev/null 2>&1
  kill $fp 2>/dev/null
  T=$(python3 -c "
import json,sys
n=0
for l in open('$t/log.jsonl'):
    ms=json.loads(l)['req'].get('messages',[])
    u=[m for m in ms if m.get('role')=='user'][:1]
    if u and 'run exactly: ' in json.dumps(u[0].get('content')): n+=1
print(n)" 2>/dev/null || echo ERR)
  R=$(cat "$t/RUNS" 2>/dev/null | wc -l); N=$(wc -l < "$t/log.jsonl" 2>/dev/null || echo 0)
  li=no; sed 's/\x1b\[[0-9;?]*[a-zA-Z]//g' "$t/s.raw" | grep -a -q -i "not logged in" && li=yes
  echo "$C | T=$T R=$R | requests $N | not-logged-in $li"; rm -rf "$t"
done; done
