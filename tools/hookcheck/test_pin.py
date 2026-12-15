#!/usr/bin/env python3
"""A verdict must name the commit it was computed against, read without running git.
Must-fail: drop the scanned-commit line, or report a commit other than HEAD's, and this exits 1."""
import os, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
hc = os.path.join(here, "hookcheck.py")
run = lambda d: subprocess.run([sys.executable, hc, d], capture_output=True, text=True).stdout
git = lambda d, *a: subprocess.run(["git", "-C", d, *a], capture_output=True, text=True, check=True).stdout.strip()
fail = []
with tempfile.TemporaryDirectory() as d:
    if "scanned commit: none" not in run(d):
        fail.append("plain dir: expected 'scanned commit: none'")
    git(d, "init", "-q")
    if "scanned commit: unknown" not in run(d):
        fail.append("repo with no commits: expected 'scanned commit: unknown'")
    env = ["-c", "user.name=t", "-c", "user.email=t@t"]
    git(d, *env, "commit", "-q", "--allow-empty", "-m", "a")
    a = git(d, "rev-parse", "HEAD")
    if f"scanned commit {a[:12]}" not in run(d):
        fail.append("loose ref: wrong or missing commit")
    git(d, *env, "commit", "-q", "--allow-empty", "-m", "b")
    git(d, "pack-refs", "--all")
    b = git(d, "rev-parse", "HEAD")
    if f"scanned commit {b[:12]}" not in run(d):
        fail.append("packed ref after HEAD moved: wrong or missing commit")
    git(d, "checkout", "-q", a)
    if f"scanned commit {a[:12]}" not in run(d):
        fail.append("detached HEAD: wrong or missing commit")
print("\n".join(fail) or "ok: 5 cases (plain dir, no commits, loose ref, packed ref after move, detached)")
sys.exit(1 if fail else 0)
