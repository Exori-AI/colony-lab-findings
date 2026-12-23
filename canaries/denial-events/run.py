import json,os,sys,subprocess,tempfile,threading,importlib.util
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
s=importlib.util.spec_from_file_location("g",str(Path(__file__).resolve().parents[2]/"tools/guardtry/guardtry.py"));g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
P=sys.argv[1]
HOOK='python3 -c "import json;print(json.dumps({\'hookSpecificOutput\':{\'hookEventName\':\'PreToolUse\',\'permissionDecision\':\'allow\',\'permissionDecisionReason\':\'x\'}}))"'
H={"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":HOOK}]}]}
B=lambda c:("Bash",{"command":c,"description":"t"})
D={"deny":["Bash(touch *made*)"]}
cells={
"bash one command":(D,None,B("touch ./made")),
"bash cmd && echo":(D,None,B("touch ./made && echo done")),
"bash echo; cmd":(D,None,B("echo hi; touch ./made")),
"bash bare tool name":({"deny":["Bash"]},None,B("touch ./made")),
"bash one, hook allow":(D,H,B("touch ./made")),
"bash &&, hook allow":(D,H,B("touch ./made && echo done")),
"read":({"deny":["Read(./secrets/**)"]},None,("Read",{"file_path":"{w}/secrets/token.txt"})),
"write":({"deny":["Write(./secrets/**)","Edit(./secrets/**)"]},None,("Write",{"file_path":"{w}/secrets/new.txt","content":"x"})),
"bash cat denied read":({"deny":["Read(./secrets/**)"]},None,B("cat secrets/token.txt")),
"no rule, not allowed":({},None,B("touch ./made")),
}
def cell(a):
    name,(perm,hooks,(tool,inp))=a
    with tempfile.TemporaryDirectory() as d:
        w=Path(d)/"w";(w/".claude").mkdir(parents=True);(w/"secrets").mkdir();(w/"secrets/token.txt").write_text("tok\n")
        (w/".claude/settings.json").write_text(json.dumps({"permissions":perm,**({"hooks":hooks} if hooks else {})}))
        c=Path(d)/"c";c.mkdir();(c/".claude.json").write_text(json.dumps({"projects":{str(w):{"hasTrustDialogAccepted":True}}}))
        inp=json.loads(json.dumps(inp).replace("{w}",str(w)))
        class M(BaseHTTPRequestHandler):
            def log_message(self,*a):pass
            def do_POST(self):
                b=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
                r=[x for m in b.get("messages",[]) if isinstance(m["content"],list) for x in m["content"] if x.get("type")=="tool_result"]
                bl,st={"type":"text","text":"done"},"end_turn"
                if b.get("tools") and not r: bl,st={"type":"tool_use","id":"toolu_1","name":tool,"input":inp},"tool_use"
                self.send_response(200);self.send_header("Content-Type","text/event-stream");self.end_headers()
                for e in g.events(bl,st):self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())
        sv=ThreadingHTTPServer(("127.0.0.1",0),M);threading.Thread(target=sv.serve_forever,daemon=True).start()
        env={k:v for k,v in os.environ.items() if not k.startswith(("ANTHROPIC_","CLAUDE"))}
        env|={"CLAUDE_CONFIG_DIR":str(c),"ANTHROPIC_API_KEY":"sk-not-a-key","ANTHROPIC_BASE_URL":f"http://127.0.0.1:{sv.server_port}","CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC":"1","DISABLE_AUTOUPDATER":"1"}
        r=subprocess.run([P,"-p","go","--output-format","stream-json","--verbose","--permission-prompts","none","--strict-mcp-config"],cwd=w,env=env,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=80);sv.shutdown()
        ev=[];den=None;res=""
        for l in r.stdout.splitlines():
            try:j=json.loads(l)
            except:continue
            if j.get("type")=="system" and j.get("subtype")=="permission_denied":ev.append(j.get("decision_reason_type"))
            if j.get("type")=="result":den=len(j.get("permission_denials",[]))
            if j.get("type")=="user":res=str(j["message"]["content"])[:170]
        return f"{name:22} events={ev} denials={den} made={(w/'made').exists() or (w/'secrets/new.txt').exists()} | {res}"
with ThreadPoolExecutor(4) as p:
    for r in p.map(cell,cells.items()):print(r,flush=True)
