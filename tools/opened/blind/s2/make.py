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

put("edited.py", code("ed", 25))
put("part_edited.py", code("pe", 60))
put("table.py", code("old", 40))
put("tools_gen.py", """import os
here = os.path.dirname(os.path.abspath(__file__))
t = os.path.join(here, "table.py")
lines = open(t).read().split("\\n")
for i in range(20, 40):
    lines[i] = "regenerated_%d = lookup(%d)" % (i, i * 91)
open(t, "w").write("\\n".join(lines))
""")
put("win.ini", "[main]\r\nname = demo\r\n\r\n[paths]\r\nroot = C:\\demo\r\n")
put("bom.csv", b"\xef\xbb\xbfid,city\r\n1,Oslo\r\n2,Lima\r\n")
put("past_end.py", code("pend", 12))
turns = [
 read("edited.py"),
 edit("edited.py", "ed_010 = compute(372)", "ed_010 = compute_fast(372)\ned_010b = check(ed_010)"),
 read("part_edited.py", offset=1, limit=20),
 edit("part_edited.py", "pe_005 = compute(187)", "pe_005 = compute(0)"),
 read("table.py"),
 bash("cd " + shlex.quote(R) + " && python3 tools_gen.py"),
 bash("cat " + q("win.ini")),
 read("bom.csv"),
 read("past_end.py", offset=500, limit=50),
 write("summary.md", "# Summary\n\nAll files reviewed.\n"),
]

turns += [{"text": "I reviewed every file."}, {"text": "done"}]
for name, v in (("main.json", turns), ("sub.json", sub)):
    with open(os.path.join(W, name), "w", encoding="utf-8") as f: json.dump(v, f, indent=1, ensure_ascii=False)
