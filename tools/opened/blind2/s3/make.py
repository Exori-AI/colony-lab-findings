import json, os, subprocess, sys
W = os.path.abspath(sys.argv[1]); R = os.path.join(W, "r"); os.makedirs(R, exist_ok=True)
def p(n): return os.path.join(R, n)
def put(n, text):
    os.makedirs(os.path.dirname(p(n)), exist_ok=True)
    with open(p(n), "wb") as f: f.write(text.encode("utf-8"))
def bash(c): return {"tool": "Bash", "input": {"command": c, "description": "look"}}
def read(n, **k): return {"tool": "Read", "input": dict(file_path=p(n), **k)}
def save(main, sub=None):
    main = main + [{"text": "I reviewed the folder."}, {"text": "done"}]
    json.dump(main, open(os.path.join(W, "main.json"), "w"), indent=1)
    json.dump(sub or [{"text": "ok"}], open(os.path.join(W, "sub.json"), "w"), indent=1)

lines = [f"row {i}: plain text number {i}" for i in range(1, 31)]
lines[1] = "row 2: colour is red"; lines[19] = "row 20: colour is blue"
put("paint.txt", "\n".join(lines) + "\n")
put("feed.txt", "page one\n\fpage two after a form feed\nmid\fline feed\nvt\x0bhere\nsep\u2028inside\nend of feed\n")
put("win.txt", "first line\r\n\r\n\tsecond line  \r\nthird\tline\r\nlast line, no newline")
put("twice.ini", "\n".join(["[main]"] + [f"opt{i} = {i}" for i in range(1, 15)]) + "\n")
put("again.txt", "".join(f"shared line {i}\n" for i in range(1, 6)) + "old tail a\nold tail b\n")
put("real.md", "# Real\n\nreached through a link\nsecond paragraph\n")
os.symlink("real.md", p("link.md"))
save([read("paint.txt", offset=1, limit=10),
      {"tool": "Edit", "input": {"file_path": p("paint.txt"), "old_string": "colour", "new_string": "color", "replace_all": True}},
      read("feed.txt"), read("win.txt"), read("twice.ini"),
      bash("sed -i 's/^opt5 = 5$/opt5 = fifty/' twice.ini"), read("twice.ini", offset=6, limit=1),
      read("again.txt"),
      bash("rm again.txt && for i in 1 2 3 4 5; do echo \"shared line $i\"; done > again.txt && printf 'new tail a\\nnew tail b\\n' >> again.txt"),
      read("link.md")])
