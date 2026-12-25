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

put("src/i\u0301ndice de datos.py", code("indice", 20))   # decomposed accent, as macOS writes it
put("a/config.py", code("alpha", 15))
put("b/config.py", code("beta", 15))
put("docs/release notes (v2).md", "# Release notes\n\n- caf\u00e9 mode added\n- old mode removed\n")
fn = "".join("function f%d() {\n  return %d;\n}\n" % (i, i * 11) for i in range(1, 31))
put("gap_brace.js", fn)            # line 45 is "}"
para = code("first", 30) + "\n\n\n" + code("second", 30)
put("gap_blank.py", para)          # lines 31-33 blank
put("overlap.py", code("ov", 120))
put("mixed.py", code("mix", 80))
turns = [
 read("src/i\u0301ndice de datos.py"),
 bash("cd " + q("a") + " && cat config.py"),
 bash("cat " + q("docs/release notes (v2).md")),
 read("gap_brace.js", offset=1, limit=44), read("gap_brace.js", offset=46, limit=100),
 read("gap_blank.py", offset=1, limit=30), read("gap_blank.py", offset=34, limit=30),
 read("overlap.py", offset=1, limit=70), read("overlap.py", offset=60, limit=61),
 bash("head -n 40 " + q("mixed.py") + "; echo ----; sed -n '41,80p' " + q("mixed.py")),
]

turns += [{"text": "I reviewed every file."}, {"text": "done"}]
for name, v in (("main.json", turns), ("sub.json", sub)):
    with open(os.path.join(W, name), "w", encoding="utf-8") as f: json.dump(v, f, indent=1, ensure_ascii=False)
