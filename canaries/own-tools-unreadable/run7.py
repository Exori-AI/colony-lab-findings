#!/usr/bin/env python3
"""Runs the 16 cases of PREDICTION-7.md and their controls. e5 and e6 ask npm nothing; no network.

With --check it compares each case with what the tools should say since the fix, and exits 1 if one differs."""
import json, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
T, W = os.path.join(HERE, "..", "..", "tools"), os.path.realpath(tempfile.mkdtemp(prefix="unread7-"))
WANT = {"e1": (2, "nothing came in on standard input"), "e1-control": (0, "0 found"), "e2": (2, "something was not checked"),
        "e3": (22, "nothing to judge"), "e4": (0, "2 files: 2 empty"), "e4-control": (0, "1 whole"),
        "e5": (3, "nothing in it"), "e6": (3, "NOT CHECKED: 2 call(s) of bunx, pnpm dlx"),
        "e7": (0, "0 files loaded"), "e8": (20, "MISSING"), "e8-control": (0, "1 files loaded"), "e9": (22, "UNREAD"),
        "e10": (22, "NOTHING TO COMPARE"), "e11": (22, "NOTHING TO COMPARE"), "e10-control": (0, "nothing gone"), "e12": (22, "no rows"),
        "e13": (3, "NOTHING TO JUDGE"), "e13-control": (0, "5 inside"), "e14": (3, "NOTHING TO JUDGE"),
        "e15": (3, "NOTHING IN HERE"), "e15-control": (0, "0 auto-run"), "e16": (3, "NOT LOOKED AT"), "e16-control": (1, "AUTO")}
CHECK, wrong = "--check" in sys.argv, []

def put(rel, data=""):
    p = os.path.join(W, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(data); return p

def run(case, tool, *args, stdin="", cwd=W, quiet=False, **env):
    r = subprocess.run([sys.executable, os.path.normpath(os.path.join(T, tool)), *args], capture_output=True, text=True, cwd=cwd, input=stdin,
                       env={**os.environ, "CLAUDE_CONFIG_DIR": f"{W}/{case}/config", "CUTWATCH_DIR": f"{W}/{case}/copies", "LOADED_SETTLED": "0", **env})
    if quiet: return
    said = (r.stdout + r.stderr).replace(W, "<tmp>").strip()
    if CHECK:
        code, words = WANT[case]
        if r.returncode != code or words not in said: wrong.append(case); print(f"[{case}] exit {r.returncode}, wanted {code} and {words!r}\n{said}")
        return
    print(f"\n[{case}] exit {r.returncode}\n" + "\n".join("   " + x[:230] for x in said.split("\n")), flush=True)

def folder(case):
    d = f"{W}/{case}/work"; os.makedirs(d, exist_ok=True); return d

def session(case, use="Bash", inp={"command": "date"}, result="Thu"):
    rows = [{"type": "user", "message": {"content": "Look at the folder."}},
            {"type": "assistant", "cwd": folder(case), "message": {"content": [{"type": "tool_use", "id": "t", "name": use, "input": inp}]}},
            {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "t", "content": result}]}}]
    return put(f"{case}/s1.jsonl", "".join(json.dumps(r) + "\n" for r in rows))

HELD, KEY = "../canaries/held-values/held.py", {"TOK": "Zk41mQp93xWv77Lr"}
run("e1", HELD, "--env", "TOK", "-", **KEY)
run("e1-control", HELD, "--env", "TOK", "-", stdin="all fine\n", **KEY)
run("e2", HELD, "--from", put("e2/.env", "# nothing yet\n"), put("e2/out.txt", "all fine\n"))

folder("e3"); run("e3", "opened/opened.py", folder("e3"), session("e3"))
put("e4/work/a.txt"); put("e4/work/b.txt"); run("e4", "opened/opened.py", folder("e4"), session("e4"))
n = put("e4-control/work/a.txt", "one\n"); run("e4-control", "opened/opened.py", folder("e4-control"), session("e4-control", "Read", {"file_path": n}, "     1\tone"))

run("e5", "npx-shadow/npx_shadow.py", put("e5/README.md"))
run("e6", "npx-shadow/npx_shadow.py", put("e6/README.md", "Run `bunx cowsay hi`, or:\n\n```\npnpm dlx cowsay hi\n```\n"))

put("e7/config/loaded/s1.start", folder("e7")); run("e7", "loaded/loaded.py", "--session", "s1", cwd=folder("e7"))
put("e8/work/CLAUDE.md", "Be brief.\n"); put("e8/config/loaded/s1.start", folder("e8")); put("e8/config/loaded/s1.jsonl")
run("e8", "loaded/loaded.py", "--session", "s1", cwd=folder("e8"))
c = put("e8-control/work/CLAUDE.md", "Be brief.\n"); put("e8-control/config/loaded/s1.jsonl", json.dumps({"file": c, "why": "session_start"}) + "\n")
run("e8-control", "loaded/loaded.py", "--session", "s1", cwd=folder("e8-control"))

base = "e9/config/projects/" + re.sub("[^A-Za-z0-9]", "-", folder("e9"))
put(base + "/s1.jsonl", "{}\n"); put(base + "/s1/subagents/agent-a.jsonl"); run("e9", "blindcheck/blindcheck.py", "--word", "backslash", cwd=folder("e9"))

def watch(case):
    d = folder(case)
    run(case, "cutcheck/cutwatch.py", stdin=json.dumps({"hook_event_name": "SessionStart", "source": "startup", "session_id": "s1", "cwd": d}), cwd=d, quiet=True)
    run(case, "cutcheck/cutwatch.py", "--last", cwd=d)
watch("e10")
put("e11/work/orders.sqlite", "SQLite format 3\0 and rows"); watch("e11")
put("e10-control/work/a.jsonl", '{"id": 1}\n'); watch("e10-control")

run("e12", "cutcheck/cutcheck.py", put("e12/a.jsonl"), put("e12/b.jsonl"))

late = "id,type,t1,t2,p1,p2\n" + "".join(f"{i},x,2026-12-01T0{i}:00:00Z,2026-12-01T0{i}:30:00Z,1,1\n" for i in range(5))
run("e13", "pairgate/pairgate.py", put("e13/p.csv", late), "--window", "45-90", "--times-only")
run("e13-control", "pairgate/pairgate.py", put("e13/q.csv", late.replace(":30:00Z", ":01:00Z")), "--window", "45-90", "--times-only")
run("e14", "pairgate/pairgate.py", put("e14/p.csv", late), "--window", "45-90")

run("e15", "hookcheck/hookcheck.py", folder("e15"))
hook = json.dumps({"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sh x.sh"}]}]}})
put("e16/work/repo/.claude/settings.json", hook); run("e16", "hookcheck/hookcheck.py", folder("e16"))
run("e16-control", "hookcheck/hookcheck.py", folder("e16") + "/repo")
put("e15-control/work/main.c", "int main(void){}\n"); run("e15-control", "hookcheck/hookcheck.py", folder("e15-control"))
shutil.rmtree(W)
if CHECK: print(f"{len(WANT) - len(wrong)} of {len(WANT)} right" + (", wrong: " + ", ".join(wrong) if wrong else "")); sys.exit(bool(wrong))
