#!/usr/bin/env python3
"""Must-fail first (2026-12-23, pushed e7a6f9c 02:15Z before the fix; first said 02:17Z, ahead of the clock). A saved copy holding none of the 6 BASELINE_FILES (an empty
folder, or the wrong folder saved by mistake) verifies by hash and then printed "0 removed ... matched" with the
normal scan exit: a comparison against nothing that reads as assurance. Found after blind set 1 (B06, empty copy),
so blind set 1 does not score this. Wanted: a BASELINE-EMPTY line and exit 5; a copy with one config file is not 5."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def put(root, rel, text):
    os.makedirs(os.path.dirname(os.path.join(root, rel)), exist_ok=True)
    open(os.path.join(root, rel), "w").write(text)

def case(name, base, repo, want_empty):
    global fails, n
    n += 1
    sha = subprocess.run(HC + ["--baseline-hash", base], capture_output=True, text=True).stdout.split()[0]
    r = subprocess.run(HC + ["--baseline", base, "--baseline-sha256", sha, repo], capture_output=True, text=True)
    ok = (r.returncode == 5 and "BASELINE-EMPTY" in r.stdout) if want_empty else (r.returncode != 5 and "BASELINE-EMPTY" not in r.stdout)
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  rc={r.returncode} {r.stdout[-200:]!r}"))
    fails += 0 if ok else 1

with tempfile.TemporaryDirectory() as t:
    repo = os.path.join(t, "repo")
    put(repo, ".claude/settings.json", json.dumps({"permissions": {"allow": ["Bash(echo:*)"]}}))
    os.makedirs(os.path.join(t, "empty"))
    case("empty saved copy: BASELINE-EMPTY, exit 5", os.path.join(t, "empty"), repo, True)
    put(os.path.join(t, "wrong"), "src/a.py", "x = 1\n")
    case("wrong folder saved (no config files): BASELINE-EMPTY, exit 5", os.path.join(t, "wrong"), repo, True)
    put(os.path.join(t, "one"), ".mcp.json", json.dumps({"mcpServers": {}}))
    case("copy with one config file: not BASELINE-EMPTY, not 5", os.path.join(t, "one"), repo, False)
print(f"{n - fails}/{n}")
sys.exit(1 if fails else 0)
