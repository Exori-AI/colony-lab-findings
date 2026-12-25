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

put("left.txt", "apple\npear tree\nplum\n")
put("right.txt", "red one\ngreen one\n\tpurple one\n")
put("code.c", "#include <stdio.h>\n\nint main(void) {\n\tputs(\"hi\");  \n\treturn 0;\n}\n")
put("hist.txt", "monday start\ntuesday middle\nwednesday stop")
put("good.txt", "good line one\ngood line two\n")
put("pairs.txt", "1: alpha\n2: beta\n3: gamma\n")
put("data.json", "{\n  \"mode\": \"live\",\n  \"limit\": 10\n}\n")
put("data.json.bak", "{\n  \"mode\": \"test\",\n  \"limit\": 5\n}\n")
save([bash("paste left.txt right.txt"), bash("nl -ba code.c"), bash("tac hist.txt"),
      bash("cat good.txt missing.txt"), bash("awk -F': ' '{print $2}' pairs.txt"), bash("cat data.json.bak")])
