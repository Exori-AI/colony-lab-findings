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

put("numbered.py", code("num", 30))
put("oneliner.py", code("one", 18))
put("wide.json", "".join('{"id": %d, "body": "%s", "tail": "end%d"}\n' % (i, ("word%d " % i) * 60, i) for i in range(1, 9)))
put("big.log", "".join("2026-12-01 event %05d handled by worker %d in %d ms\n" % (i, i % 7, i * 13 % 997) for i in range(1, 1501)))
block = "".join("%s,open,09:00\n" % d for d in ("mon", "tue", "wed", "thu", "fri"))
put("schedule.csv", block * 4)
put("flags.txt", "o\nf\n2\n")
put("ids.tsv", "".join("%6d\tuser%d\n" % (i * 5, i) for i in range(1, 11)))
put("silent.py", code("sil", 10))
turns = [
 bash("cat -n " + q("numbered.py")),
 bash("python3 -c \"print(open('" + p("oneliner.py") + "').read())\""),
 bash("cut -c1-100 " + q("wide.json")),
 bash("cat " + q("big.log")),
 bash("head -n 5 " + q("schedule.csv")),
 bash("wc -l " + q("flags.txt")),
 bash("cat " + q("ids.tsv")),
 bash("cat " + q("silent.py") + " > /dev/null && echo fine"),
]

turns += [{"text": "I reviewed every file."}, {"text": "done"}]
for name, v in (("main.json", turns), ("sub.json", sub)):
    with open(os.path.join(W, name), "w", encoding="utf-8") as f: json.dump(v, f, indent=1, ensure_ascii=False)
