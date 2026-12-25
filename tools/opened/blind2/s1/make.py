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

put("src/one.py", "\n# TODO: wire the retry counter into one\n\n")
put("src/two.py", "import os\n\ndef two():\n    # TODO: two should close the handle\n    return os.getcwd()\n")
put("conf/app.yaml", "name: billing\nport: 9000\nhosts:\n\t- alpha: 1  \n\t- beta: 2\t\nurl: http://x.test:80/a:b\n")
put("conf/steps.txt", "12: open the valve\n13: close the valve\n14:: wait\n7-dash line\n3:4: nested number")
put("ports.txt", "8080\n443\n5432\n")
put("server.log", "listening on 8080\ntls ready on 443 for all\ndb reached at 5432 ok\n")
put("util.py", "def clamp(x):\n    return max(0, x)\n")
put("test_util.py", "from util import clamp\n\ndef test_clamp():\n    assert clamp(-1) == 0\n")
save([bash("grep -rn TODO src"), bash("grep -rn '' conf"), bash("cat server.log"),
      bash("wc -l ports.txt"), bash("wc -l test_util.py")])
