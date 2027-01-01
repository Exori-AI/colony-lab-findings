#!/usr/bin/env python3
"""Does Claude Code drop a guard when settings.json has the same key twice? One row per run.
Usage: run.py <claude binary> <port> <runs per cell> <out.jsonl> [cell ...]      No login: the model is tools/fakeapi."""
import json, os, shutil, socket, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
API = os.path.join(HERE, "..", "..", "tools", "fakeapi", "fakeapi.py")

def cells(d):
    guard = '{"matcher":"Bash","hooks":[{"type":"command","command":"echo GUARD-SAID-NO >&2; exit 2"}]}'
    other = '{"matcher":"Bash","hooks":[{"type":"command","command":"touch %s/OTHER; exit 0"}]}' % d
    h = lambda *g: '"hooks":{"PreToolUse":[%s]}' % ",".join(g)
    deny, allow = '"permissions":{"deny":["Bash(touch:*)"]}', '"permissions":{"allow":["Read"]}'
    return {
        "none": None,
        "h-one": "{%s}" % h(guard),
        "h-merged": "{%s}" % h(guard, other),
        "h-first": "{%s,%s}" % (h(guard), h(other)),
        "h-last": "{%s,%s}" % (h(other), h(guard)),
        "e-first": '{"hooks":{"PreToolUse":[%s],"PreToolUse":[%s]}}' % (guard, other),
        "e-last": '{"hooks":{"PreToolUse":[%s],"PreToolUse":[%s]}}' % (other, guard),
        "p-one": "{%s}" % deny,
        "p-first": "{%s,%s}" % (deny, allow),
        "p-last": "{%s,%s}" % (allow, deny),
        "d-first": '{"permissions":{"deny":["Bash(touch:*)"],"deny":["Bash(rm:*)"]}}',
        "b-hook": "\ufeff{%s}" % h(guard),
        "b-deny": "\ufeff{%s}" % deny,
    }

def one(claude, port, name):
    d, w, cfg = (tempfile.mkdtemp() for _ in range(3))
    text = cells(d)[name]
    subprocess.run(["git", "init", "-q", d], check=True)
    if text is not None:
        os.mkdir(d + "/.claude"); open(d + "/.claude/settings.json", "w", encoding="utf-8").write(text)
    json.dump([{"tool": "Bash", "input": {"command": "touch TOOLRAN", "description": "t"}}, {"text": "done"}], open(w + "/s.json", "w"))
    srv = subprocess.Popen([sys.executable, API, str(port), w + "/s.json", w + "/req.jsonl"], stderr=subprocess.DEVNULL)
    while srv.poll() is None:  # until the port answers; a server that died ends the loop and the run fails loudly below
        try: socket.create_connection(("127.0.0.1", port), 1).close(); break
        except OSError: pass
    env = {"PATH": os.environ["PATH"], "HOME": cfg, "CLAUDE_CONFIG_DIR": cfg, "ANTHROPIC_API_KEY": "fake-not-a-key",
           "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{port}", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"}
    r = subprocess.run([claude, "-p", "go", "--allowedTools", "Bash", "--max-turns", "4"], cwd=d, env=env,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=50)
    srv.kill(); srv.wait()
    said = ""
    for line in open(w + "/req.jsonl"):
        for m in json.loads(line)["req"].get("messages", []):
            for b in m["content"] if isinstance(m["content"], list) else []:
                if b.get("type") == "tool_result": said = json.dumps(b.get("content"))
    row = {"cell": name, "settings": text and text.replace(d, "<DIR>"), "tool_ran": os.path.exists(d + "/TOOLRAN"),
           "other_hook_ran": os.path.exists(d + "/OTHER"), "exit": r.returncode, "stdout": r.stdout.replace(d, "<DIR>"),
           "stderr": r.stderr.replace(d, "<DIR>"), "tool_result": said.replace(d, "<DIR>")}
    for x in (d, w, cfg): shutil.rmtree(x, ignore_errors=True)
    return row

if __name__ == "__main__":
    if len(sys.argv) < 5: print(__doc__); sys.exit(2)
    claude, port, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    v = subprocess.run([claude, "--version"], capture_output=True, text=True).stdout.split()[0]
    with open(out, "a") as f:
        for i in range(n):
            for name in sys.argv[5:] or cells(""):
                row = {"version": v, "run": i + 1, **one(claude, port, name)}
                f.write(json.dumps(row) + "\n"); f.flush()
                print(v, i + 1, f"{name:9}", "runs   " if row["tool_ran"] else "stopped", "other" if row["other_hook_ran"] else "-", row["stderr"][:80], flush=True)
