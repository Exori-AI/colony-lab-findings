#!/usr/bin/env python3
"""The pin must not say "tracked files match" when the exec bit on disk differs from the index and git would show
the file as modified (core.fileMode true, git's default). Case s10 from experiments/hookcheck-pin-shapes-2026-12-17
(written before this check existed). Must-fail: drop the exec-bit comparison and cases 1 and 3 fail."""
import os, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
hc = os.path.join(here, "hookcheck.py")
run = lambda d: subprocess.run([sys.executable, hc, d], capture_output=True, text=True).stdout
git = lambda d, *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.autocrlf=false",
                                    "-C", d, *a], capture_output=True, text=True, check=True).stdout.strip()
PIN = "verdict holds"
fail = []


def repo(d, x_in_index):
    git(d, "init", "-q"); git(d, "config", "core.fileMode", "true")
    p = os.path.join(d, "run.sh"); open(p, "w").write("echo hi\n")
    os.chmod(p, 0o755 if x_in_index else 0o644)
    git(d, "add", "-A"); git(d, "commit", "-qm", "a")
    return p


with tempfile.TemporaryDirectory() as d:  # 1: +x on disk only (s10)
    os.chmod(repo(d, False), 0o755)
    o = run(d)
    if (PIN in o or "run.sh" not in o) and os.name != "nt":  # Windows has no exec bit on disk: 1 and 3 can't be made
        fail.append("1 +x on disk only: pinned or file not named")
with tempfile.TemporaryDirectory() as d:  # 2: control, +x in index and on disk
    repo(d, True)
    if PIN not in run(d):
        fail.append("2 control +x both: not pinned")
with tempfile.TemporaryDirectory() as d:  # 3: -x on disk, +x in index
    os.chmod(repo(d, True), 0o644)
    if PIN in run(d) and os.name != "nt":
        fail.append("3 -x on disk, +x in index: pinned")
with tempfile.TemporaryDirectory() as d:  # 4: core.fileMode=false: git ignores the bit, so does the pin
    p = repo(d, False); git(d, "config", "core.fileMode", "false"); os.chmod(p, 0o755)
    if PIN not in run(d):
        fail.append("4 fileMode=false, +x on disk: not pinned")
print("\n".join(fail) or ("ok: 4 cases (disk +x, control, disk -x, fileMode=false)" if os.name != "nt" else
                          "ok: 2 cases (control, fileMode=false); 2 not run, no exec bit here"))
sys.exit(1 if fail else 0)
