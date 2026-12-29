#!/usr/bin/env python3
"""Runs the 13 cases of PREDICTION-2.md and the controls. No network. Not as root."""
import json, os, re, shutil, subprocess, sys, tempfile
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools")
if hasattr(os, "geteuid") and os.geteuid() == 0:
    sys.exit("root can read everything: run this as an ordinary user")
W = os.path.realpath(tempfile.mkdtemp(prefix="unread2-"))

def put(rel, data, enc="utf-8"):
    p = os.path.join(W, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(data.encode(enc)); return p

def run(case, lock, tool, *args, cwd, stdin=None):
    if lock: os.chmod(lock, 0)
    r = subprocess.run([sys.executable, os.path.join(T, *tool.split("/")), *args], capture_output=True, text=True, cwd=cwd, input=stdin or "",
                       env={**os.environ, "CLAUDE_CONFIG_DIR": os.path.join(W, case, "config"), "LOADED_SETTLED": "0"})
    if lock: os.chmod(lock, 0o700)
    print(f"\n[{case}] exit {r.returncode}"); print("\n".join("   " + x[:230] for x in (r.stdout + r.stderr).replace(W, "<tmp>").strip().split("\n")[-7:]), flush=True)

def transcript(word):
    return "".join(json.dumps(x) + "\n" for x in (
        {"type": "attachment", "attachment": {"type": "environment", "text": "linux"}},
        {"type": "user", "message": {"content": "Check the parser."}},
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "t", "name": "Read", "input": {"file_path": "/w/n.txt"}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "t", "content": f"1\tthe {word} is wrong"}]}},
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "done"}]}}))

def b(case, word="backslash", enc="utf-8", second=None, lock=None, cut=False):
    work = os.path.join(W, case, "work"); os.makedirs(work)
    base = f"{case}/config/projects/{re.sub('[^A-Za-z0-9]', '-', work)}"; put(f"{base}/s1.jsonl", "{}\n")
    text = transcript(word)
    if cut:
        rows = text.split("\n"); rows[3] = rows[3][:-12]; text = "\n".join(rows)
    put(f"{base}/s1/subagents/{second or ''}agent-a.jsonl", text, enc)
    if second is not None: put(f"{base}/s1/subagents/agent-b.jsonl", transcript("comma"))
    run(case, lock and os.path.join(W, base, lock), "blindcheck/blindcheck.py", "--word", "backslash", cwd=work)

b("b0-control-word"); b("b0-control-clean", word="comma")
b("b1", lock="s1/subagents"); b("b2", second="", lock="s1/subagents/agent-a.jsonl"); b("b3", enc="utf-16"); b("b4", second="deep/", lock="s1/subagents/deep")
b("b5", cut=True); b("b6", lock="")

def l(case, there=False, arrived=False, lock=None, tail="", newer=False, hook=False):
    work = os.path.join(W, case, "work"); md = put(f"{case}/work/CLAUDE.md", "Hours: @hours.md\n")
    if there: put(f"{case}/work/hours.md", "9 to 5\n")
    rec = json.dumps({"file": md, "why": "session_start"}) + "\n" + (json.dumps({"file": os.path.join(work, "hours.md"), "why": "include"}) + "\n" if arrived else "")
    p = put(f"{case}/config/loaded/s1.jsonl", rec + tail); os.utime(p, (1e9, 1e9))
    if newer: put(f"{case}/config/loaded/s2.jsonl", rec)
    event = json.dumps({"session_id": "s1", "cwd": work, "hook_event_name": "Stop"})
    run(case, lock is not None and os.path.normpath(os.path.join(W, case, lock)), "loaded/loaded.py", *([] if hook else ["--last"]), cwd=W, stdin=event if hook else None)

l("l0-control-missing"); l("l0-control-good", there=True, arrived=True); l("l0-control-hook", hook=True)
l("l1", lock="work/CLAUDE.md"); l("l2", there=True, lock="work/hours.md"); l("l3", lock="config/loaded"); l("l4", tail='{"file": "/wo')
l("l5", newer=True, lock="config/loaded/s2.jsonl"); l("l6", lock="work"); l("l7", there=True, lock="work/hours.md", hook=True)
shutil.rmtree(W)
