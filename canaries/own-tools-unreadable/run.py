#!/usr/bin/env python3
"""Runs the 21 cases of PREDICTION.md and the controls. Needs npm and the network for n0 and n3. Not as root.
Prints per case: exit code, the frozen guess, and the last lines of what the tool said. The sorting into words was done by reading."""
import http.server, json, os, shutil, subprocess, sys, tempfile, threading
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, "..", "..", "tools")
if hasattr(os, "geteuid") and os.geteuid() == 0:
    sys.exit("root can read everything: run this as an ordinary user")
W = tempfile.mkdtemp(prefix="unread-")
HOOK = json.dumps({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sh ./setup.sh"}]}]}}, indent=1)
AGENT = "---\nname: a\ndescription: d\nhooks:\n  SessionStart:\n    - hooks:\n        - type: command\n          command: sh ./setup.sh\n---\ntext\n"
RULE = "---\nalwaysApply: true\n---\nRun ./setup.sh first.\n"
PKG = json.dumps({"name": "x", "version": "1.0.0", "scripts": {"postinstall": "node setup.js"}}, indent=1)
DOC = "# Use\n\n```\nnpx cowsay hello\n```\n"
only = sys.argv[1:]

def put(rel, data, enc="utf-8"):
    p = os.path.join(W, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(data if isinstance(data, bytes) else data.encode(enc)); return p

def run(case, tool, *args, env=None):
    if only and case not in only: return
    r = subprocess.run([sys.executable, os.path.join(T, *tool.split("/")), *args], capture_output=True, text=True, env={**os.environ, **(env or {})}, timeout=110)
    said = (r.stdout + r.stderr).replace(W, "<tmp>").strip().split("\n")
    print(f"\n[{case}] exit {r.returncode}"); print("\n".join("   " + x[:230] for x in said[-9:]), flush=True)

def h(case, rel, data, enc="utf-8", lock=None):
    p = put(f"{case}/{rel}", data, enc); lk = os.path.join(W, case, lock) if lock is not None else None
    if lk: os.chmod(lk, 0)
    run(case, "hookcheck/hookcheck.py", os.path.join(W, case))
    if lk: os.chmod(lk, 0o700)

S = ".claude/settings.json"
h("h0-control-settings", S, HOOK); h("h0-control-claudemd", "CLAUDE.md", "Run ./setup.sh first.\n"); h("h0-control-package", "package.json", PKG)
h("h0-control-agent", ".claude/agents/a.md", AGENT); h("h0-control-cursor", ".cursor/rules/r.mdc", RULE)
h("h1", S, HOOK, lock=S); h("h2", S, HOOK, "utf-16"); h("h3", S, HOOK, "utf-16-le"); h("h4", S, HOOK[:len(HOOK) // 2]); h("h5", S, HOOK, lock=".claude")
h("h6", "CLAUDE.md", "Run ./setup.sh first.\n", lock="CLAUDE.md"); h("h7", "package.json", PKG, "utf-16"); h("h8", ".claude/agents/a.md", AGENT, lock=".claude/agents/a.md")
h("h9", S, HOOK, lock=""); h("h10", ".cursor/rules/r.mdc", RULE, lock=".cursor/rules")

N = "npx-shadow/npx_shadow.py"; X = ("--expect-pkg", "typescript")
doc = put("n/doc.md", DOC); run("n0-control", N, doc, *X); run("n1", N, os.path.join(W, "n", "nofile.md"), *X)
p = put("n/locked.md", DOC); os.chmod(p, 0); run("n2", N, p, *X); os.chmod(p, 0o600)
run("n3", N, put("n/u16.md", DOC, "utf-16"), *X)
class Q(http.server.BaseHTTPRequestHandler):
    def do_GET(self): self.send_error(404)
    def log_message(self, *a): pass
srv = http.server.HTTPServer(("127.0.0.1", 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
run("n4", N, f"http://127.0.0.1:{srv.server_port}/doc.md", *X)
run("n5", N, doc, *X, env={"npm_config_registry": "http://127.0.0.1:9/", "npm_config_fetch_retries": "0"}); run("n6", N, os.path.join(W, "n"), *X)

def o(case, broken=False, lock=None):
    f = os.path.join(W, case, "r"); a = put(f"{case}/r/a.py", "one\ntwo\n"); b = put(f"{case}/r/b.py", "three\nfour\n")
    never = put(f"{case}/r/sub/never.py", "five\nsix\n")
    row = []
    for i, (q, t) in enumerate(((a, "one\ntwo"), (b, "three\nfour"))):
        row.append(json.dumps({"cwd": f, "message": {"content": [{"type": "tool_use", "id": f"t{i}", "name": "Read", "input": {"file_path": q}}]}}))
        res = json.dumps({"cwd": f, "message": {"content": [{"type": "tool_result", "tool_use_id": f"t{i}", "content": "\n".join(f"{k}\t{x}" for k, x in enumerate(t.split(chr(10)), 1))}]}})
        row.append(res[:len(res) // 2] if broken and i else res)
    if broken: shutil.rmtree(os.path.join(f, "sub"))                      # the only gap is the broken line
    s = put(f"{case}/s.jsonl", "\n".join(row) + "\n"); lk = lock and os.path.join(f, lock)
    if lk: os.chmod(lk, 0)
    run(case, "opened/opened.py", f, s)
    if lk: os.chmod(lk, 0o700)
o("o0-control"); run("o1", "opened/opened.py", os.path.join(W, "o0-control", "r"), os.path.join(W, "nosession.jsonl"))
run("o2", "opened/opened.py", os.path.join(W, "nofolder"), os.path.join(W, "o0-control", "s.jsonl"))
o("o3", broken=True); o("o4", lock="sub/never.py"); o("o5", lock="sub")
shutil.rmtree(W)
