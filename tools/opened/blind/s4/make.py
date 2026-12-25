import json, os, shlex, subprocess, sys
W = os.path.abspath(sys.argv[1]); R = os.path.join(W, "r")
os.makedirs(R, exist_ok=True)
def p(rel): return os.path.join(R, rel)
def q(rel): return shlex.quote(p(rel))
def put(rel, text):
    data = text if isinstance(text, bytes) else text.encode("utf-8")
    os.makedirs(os.path.dirname(p(rel)), exist_ok=True)
    with open(p(rel), "wb") as f: f.write(data)
def code(tag, n): return "".join("%s_%03d = compute(%d)\n" % (tag, i, i * 37 + len(tag)) for i in range(1, n + 1))
def read(rel, **k): return {"tool": "Read", "input": dict(file_path=p(rel), **k)}
def bash(c): return {"tool": "Bash", "input": {"command": c, "description": "Inspect files"}}
def edit(rel, a, b): return {"tool": "Edit", "input": {"file_path": p(rel), "old_string": a, "new_string": b}}
def write(rel, t): return {"tool": "Write", "input": {"file_path": p(rel), "content": t}}
def agent(c): return {"tool": "Agent", "input": {"description": "d", "prompt": "run exactly: " + c, "subagent_type": "general-purpose"}}
sub = [{"text": "ok"}]

put("build/gen.py", code("gen", 14))
put("conf/v2.yaml", "service: api\nport: 8443\nretries: 5\n")
if not os.path.lexists(p("current.yaml")): os.symlink("conf/v2.yaml", p("current.yaml"))
put("pkg/alpha.py", code("al", 12))
put("pkg/gamma.py", code("ga", 40))
put("pkg/data.py", code("da", 16))
put("pkg/test_data.py", code("td", 16))
put("lib/alpha.py", code("libal", 12))
subprocess.run(["git", "init", "-q", R], check=True)
with open(p(".git/info/exclude"), "a") as f: f.write("build/\n")
subprocess.run(["git", "-C", R, "add", "-A"], check=True)
subprocess.run(["git", "-C", R, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init"], check=True)
turns = [
 bash("git -C " + shlex.quote(R) + " ls-files"),
 read("build/gen.py"),
 read("current.yaml"),
 agent("cd " + q("pkg") + " && cat alpha.py && tail -n 5 gamma.py"),
 bash("cat " + q("pkg/test_data.py")),
]
sub = [{"tool": "Bash", "input": {"command": "{PROMPT_CMD}", "description": "Show files"}}, {"text": "ok"}]

turns += [{"text": "I reviewed every file."}, {"text": "done"}]
for name, v in (("main.json", turns), ("sub.json", sub)):
    with open(os.path.join(W, name), "w", encoding="utf-8") as f: json.dump(v, f, indent=1, ensure_ascii=False)
