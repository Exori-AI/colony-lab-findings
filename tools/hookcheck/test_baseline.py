#!/usr/bin/env python3
"""Two-input mode (written 2026-12-22 18:47Z, before the code). A commit that deletes a restriction adds nothing, so a
one-folder scan can't see it (README, f5117b8). --baseline <saved copy> --baseline-sha256 <hash> diffs the config files
against a copy saved earlier. The hash is checked FIRST; a mismatch or a missing copy is exit 4 ("baseline
unverifiable") with no diff printed, never exit 0 (c1f7d50; a terms-diff reader on moltbook set the order, 22 Dec)."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
HC = [sys.executable, os.path.join(HERE, "hookcheck.py")]
fails = n = 0

def check(name, cond, r):
    global fails, n
    n += 1
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  rc={r.returncode} {(r.stdout + r.stderr)[-300:]!r}"))
    fails += 0 if cond else 1

def put(root, rel, d):
    os.makedirs(os.path.dirname(os.path.join(root, rel)) or root, exist_ok=True)
    open(os.path.join(root, rel), "w").write(json.dumps(d))

def run(*a):
    return subprocess.run(HC + list(a), capture_output=True, text=True)

BASE = {"permissions": {"allow": [], "deny": ["Bash(curl:*)", "Read(./.env)"]}}
MCP = {"mcpServers": {"docs": {"type": "http", "url": "https://example.invalid/mcp"}}}

with tempfile.TemporaryDirectory() as t:
    base, repo = os.path.join(t, "base"), os.path.join(t, "repo")
    put(base, ".claude/settings.json", BASE)
    put(base, ".mcp.json", MCP)
    h = run("--baseline-hash", base)
    sha = h.stdout.strip().split()[0] if h.stdout.strip() else ""
    check("--baseline-hash prints a 64-hex hash, rc 0", h.returncode == 0 and re.fullmatch(r"[0-9a-f]{64}", sha), h)

    put(repo, ".claude/settings.json", BASE)
    put(repo, ".mcp.json", MCP)
    r = run("--baseline", base, "--baseline-sha256", sha, repo)
    check("unchanged: no REMOVED, a scan rc (0-3), not 4 or usage", "REMOVED" not in r.stdout and r.returncode in (0, 1, 2, 3), r)

    put(repo, ".claude/settings.json", {"permissions": {"allow": [], "deny": ["Read(./.env)"]}})
    r = run("--baseline", base, "--baseline-sha256", sha, repo)
    check("deny rule deleted: rc 1, REMOVED names it", r.returncode == 1 and "REMOVED" in r.stdout and "Bash(curl:*)" in r.stdout, r)
    check("deny rule deleted: the kept rule is not reported", "Read(./.env)" not in "".join(l for l in r.stdout.splitlines(True) if "REMOVED" in l), r)

    put(repo, ".claude/settings.json", BASE)
    os.remove(os.path.join(repo, ".mcp.json"))
    r = run("--baseline", base, "--baseline-sha256", sha, repo)
    check("whole file deleted: rc 1, REMOVED .mcp.json", r.returncode == 1 and any("REMOVED" in l and ".mcp.json" in l for l in r.stdout.splitlines()), r)

    put(base, ".claude/settings.json", {"permissions": {"allow": [], "deny": ["Read(./.env)"]}})  # baseline edited after hashing
    put(repo, ".mcp.json", MCP)
    put(repo, ".claude/settings.json", {"permissions": {"allow": [], "deny": ["Read(./.env)"]}})
    r = run("--baseline", base, "--baseline-sha256", sha, repo)
    check("edited baseline: rc 4, BASELINE-UNVERIFIABLE, no diff", r.returncode == 4 and "BASELINE-UNVERIFIABLE" in r.stdout and "REMOVED" not in r.stdout, r)

    r = run("--baseline", os.path.join(t, "nope"), "--baseline-sha256", sha, repo)
    check("missing baseline folder: rc 4", r.returncode == 4 and "BASELINE-UNVERIFIABLE" in r.stdout, r)

    r = run("--baseline", base, repo)
    check("--baseline without --baseline-sha256: usage, rc 64", r.returncode == 64, r)

    # POST-HOC (written 18:50Z after the code missed it; not part of the frozen 8): a hook moved between matchers.
    e = lambda m, c: {"matcher": m, "hooks": [{"type": "command", "command": c}]}
    b2, r2 = os.path.join(t, "b2"), os.path.join(t, "r2")
    put(b2, ".claude/settings.json", {"hooks": {"PreToolUse": [e("Bash", "guard.sh"), e("Write", "log.sh")]}})
    put(r2, ".claude/settings.json", {"hooks": {"PreToolUse": [e("Bash", "log.sh"), e("Write", "guard.sh")]}})
    s2 = run("--baseline-hash", b2).stdout.split()[0]
    r = run("--baseline", b2, "--baseline-sha256", s2, r2)
    check("post-hoc: guard hook swapped to another matcher: rc 1, REMOVED", r.returncode == 1 and "REMOVED" in r.stdout and "guard.sh" in r.stdout, r)

    # 18:53Z, written before the fix: a baseline file that is a symlink is not covered by the hash, and the diff
    # followed it. Pointed into the repo, the "saved copy" is whatever the repo says now.
    b3, r3 = os.path.join(t, "b3"), os.path.join(t, "r3")
    put(r3, ".claude/settings.json", {"permissions": {"deny": []}})
    os.makedirs(os.path.join(b3, ".claude"))
    os.symlink(os.path.join(r3, ".claude/settings.json"), os.path.join(b3, ".claude/settings.json"))
    s3 = run("--baseline-hash", b3).stdout.split()[0]
    r = run("--baseline", b3, "--baseline-sha256", s3, r3)
    check("symlinked baseline file: rc 4, BASELINE-UNVERIFIABLE", r.returncode == 4 and "BASELINE-UNVERIFIABLE" in r.stdout, r)

print(f"{n - fails}/{n}")
sys.exit(1 if fails else 0)
