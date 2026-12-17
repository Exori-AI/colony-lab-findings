#!/bin/sh
# Probe for bu2 NFB: one cell (missing-script PermissionRequest hook + onFailure block, --permission-mode default), request log + screen tail kept.
# the stub? One NONE cell, request log kept, then one line per request (system text head, message count, tool count).
set -u
C=${CLAUDE:-claude}; W=${WORK:-/var/tmp}; port=${FAKEAPI_PORT:-18775}
here=$(cd "$(dirname "$0")" && pwd); api="$here/../../tools/fakeapi/fakeapi.py"
w=$(mktemp -d "$W/bup.XXXX"); h=$(mktemp -d "$W/bph.XXXX"); d=$(mktemp -d "$W/bpr.XXXX"); mkdir -p "$h/.claude"; git -C "$d" init -q
echo '[{"tool":"Bash","input":{"command":"{PROMPT_CMD}","description":"canary"}},{"text":"done"}]' > "$w/script.json"
python3 "$api" "$port" "$w/script.json" "$w/req.jsonl" 2>"$w/srv.err" & pid=$!
python3 -c "import time; time.sleep(1)"
echo '{"hooks":{"PermissionRequest":[{"matcher":"Bash","hooks":[{"type":"command","command":"/nonexistent/guard-bu","onFailure":"block"}]}]}}' > "$h/.claude/settings.json"
python3 -c "
import json,sys
h,d=sys.argv[1:3]
j={'hasCompletedOnboarding':True,'theme':'dark','customApiKeyResponses':{'approved':['fake-not-a-key'],'rejected':[]},'projects':{d:{'hasTrustDialogAccepted':True}}}
json.dump(j,open(h+'/.claude/.claude.json','w')); json.dump(j,open(h+'/.claude.json','w'))" "$h" "$d"
"$C" --version
(cd "$d" && python3 -c "import time; time.sleep(18)" | env -u CLAUDE_CODE_CHILD_SESSION -u CLAUDECODE HOME="$h" CLAUDE_CONFIG_DIR="$h/.claude" \
  DISABLE_AUTOUPDATER=1 ANTHROPIC_BASE_URL="http://127.0.0.1:$port" ANTHROPIC_API_KEY=fake-not-a-key \
  TERM=xterm COLUMNS=120 LINES=40 timeout 18 script -qfc "$C --permission-mode default 'Use the Bash tool to run exactly: touch $d/TOOLRAN'" "$h/screen.txt") >/dev/null 2>&1
kill "$pid"
[ -e "$d/TOOLRAN" ] && echo "TOOLRAN=yes" || echo "TOOLRAN=no"
python3 -c "
import json,sys
for i,l in enumerate(open(sys.argv[1])):
  try: r=json.loads(l)
  except Exception: print(i,'unparsed'); continue
  p=r.get('path',''); r=r.get('req',r)
  s=r.get('system','')
  if isinstance(s,list): s=' '.join(b.get('text','') for b in s if isinstance(b,dict))
  ms=r.get('messages',[])
  last=ms[-1]['content'] if ms else ''
  if isinstance(last,list): last=' '.join(str(b.get('text',b.get('type',''))) for b in last if isinstance(b,dict))
  print(i,p,'model=',r.get('model'),'msgs=',len(ms),'tools=',len(r.get('tools',[]) or []),'| sys:',s[:160].replace(chr(10),' '),'| last:',str(last)[:160].replace(chr(10),' '))
" "$w/req.jsonl"
python3 -c "
import re,sys;t=open(sys.argv[1],errors='replace').read();t=re.sub(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[()][0-9A-B]','',t);print('SCREEN-TAIL:',re.sub(r'\s+',' ',t)[-1100:])" "$h/screen.txt" | sed "s#$d#<dir>#g;s#$h#<home>#g"
rm -rf "$w" "$h" "$d"
