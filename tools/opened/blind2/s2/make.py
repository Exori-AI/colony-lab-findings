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

def git(*a):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t.test", "-c", "commit.gpgsign=false", *a],
                   cwd=R, check=True, stdout=subprocess.DEVNULL)
app = [f"app_setting_{i} = {i * 7}" for i in range(1, 13)]
api = [f"def api_{i}(): return 'route {i}'" for i in range(1, 41)]
put("app.py", "\n".join(app) + "\n")
put("api.py", "\n".join(api) + "\n")
put("orig.py", "import sys\n\ndef orig(a):\n    return a + 1\n\nprint(orig(2))\n")
put("notes.md", "# Notes\n\nfirst note about the release\n")
cfg = [f"key{i}=value{i}" for i in range(1, 21)]
put("old.cfg", "\n".join(cfg) + "\n")
put("new.cfg", "\n".join(cfg[:9] + ["key10=changed"] + cfg[10:]) + "\n")
git("init", "-q"); git("add", "."); git("commit", "-qm", "first")
put("fresh.py", "class Fresh:\n    \"\"\"Added late.\"\"\"\n\n    def go(self):\n        return '+' + '-'\n")
put("notes.md", "# Notes\n\nfirst note about the release\nsecond note, still unseen\n")
git("add", "."); git("commit", "-qm", "add fresh")
app[5] = "app_setting_6 = 9999"; put("app.py", "\n".join(app) + "\n")
api[19] = "def api_20(): return 'moved route'"; put("api.py", "\n".join(api) + "\n")
put("loose.txt", "- first bullet\n+ second bullet\n--- not a header\n@@ odd @@\nlast without newline")
save([bash("git show HEAD --stat"), bash("git show HEAD -- '*.py'"), bash("git show HEAD:app.py"),
      bash("git diff api.py"), bash("diff old.cfg new.cfg"),
      bash("git diff --no-index /dev/null loose.txt"), read("orig.py"), bash("git mv orig.py moved.py")])
