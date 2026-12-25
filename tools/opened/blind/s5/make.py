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

put("app/[id]/page.tsx", "export default function Item() {\n  return <p>item</p>;\n}\n")
put("app/page.tsx", "export default function Home() {\n  return <h1>home</h1>;\n}\n")
put("mods/one.js", code("m1", 9))
put("top.py", code("top", 11))
put("long.py", "".join("a%d=%d\n" % (i, i % 10) for i in range(1, 2501)))
put("feed.c", "int first;\n\x0c\nint second; /* a\x0cb */\nint third;\n")
put("todo.py", code("td", 10) + "# TODO fix\n")
put("nothing.txt", "")
turns = [
 bash("cat " + q("app/[id]/page.tsx")),
 bash("cd " + shlex.quote(R) + " && cat mods/*.js"),
 {"tool": "Read", "input": {"file_path": R + "/mods/../top.py"}},
 read("long.py"),
 read("feed.c"),
 bash("grep -n TODO " + q("todo.py")),
]

turns += [{"text": "I reviewed every file."}, {"text": "done"}]
for name, v in (("main.json", turns), ("sub.json", sub)):
    with open(os.path.join(W, name), "w", encoding="utf-8") as f: json.dump(v, f, indent=1, ensure_ascii=False)
