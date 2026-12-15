#!/usr/bin/env python3
"""Working tree vs index, read without running git. Each case builds a repo with real git, then checks
hookcheck's 'working tree vs index' line. Must-fail: a tree_state() that always says '0 differ', or a v4
path decoder that ignores prefix compression, fails here."""
import os, re, shutil, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
hc = os.path.join(here, "hookcheck.py")
run = lambda d: subprocess.run([sys.executable, hc, d], capture_output=True, text=True).stdout
ENV = ["-c", "user.name=t", "-c", "user.email=t@t"]
git = lambda d, *a: subprocess.run(["git", "-C", d, *ENV, *a], capture_output=True, text=True, check=True).stdout


def line(out):
    m = re.search(r"^working tree vs index: .*$", out, re.M)
    return m.group(0) if m else ""


def repo(d, fmt=None):
    git(d, "init", "-q", *(["--object-format=" + fmt] if fmt else []))
    os.makedirs(os.path.join(d, ".claude", "agents"))
    files = {"a.txt": "a\n", "b.txt": "b\n", ".claude/settings.json": "{}\n",
             ".claude/agents/one.md": "1\n", ".claude/agents/onetwo.md": "12\n"}
    for k, v in files.items():
        with open(os.path.join(d, k), "w") as f:
            f.write(v)
    os.symlink("a.txt", os.path.join(d, "link"))
    git(d, "add", ".")
    git(d, "commit", "-qm", "a")


cases, fail = [], []


def case(name, cond, out):
    cases.append(name)
    if not cond:
        fail.append(f"{name}: got {line(out)!r}")


with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "plain"); os.mkdir(d)
    out = run(d); case("plain dir: no index", "no index (not checked)" in out, out)

    d = os.path.join(t, "clean"); os.mkdir(d); repo(d)
    out = run(d); case("clean v2: 0 differ", "6 tracked, 0 differ" in out, out)

    with open(os.path.join(d, "a.txt"), "a") as f:
        f.write("x\n")
    out = run(d); case("edited file: 1 differ", "1 differ: a.txt" in out, out)
    git(d, "checkout", "--", "a.txt"); os.remove(os.path.join(d, "b.txt"))
    out = run(d); case("deleted file: 1 differ", "1 differ: b.txt" in out, out)
    git(d, "checkout", "--", "b.txt"); os.remove(os.path.join(d, "link")); os.symlink("b.txt", os.path.join(d, "link"))
    out = run(d); case("symlink retargeted: 1 differ", "1 differ: link" in out, out)
    os.remove(os.path.join(d, "link")); os.symlink("a.txt", os.path.join(d, "link"))
    out = run(d); case("symlink restored: 0 differ", "0 differ" in out, out)

    with open(os.path.join(d, ".claude", "settings.local.json"), "w") as f:
        f.write("{}\n")
    out = run(d); case("untracked settings.local.json listed",
                       "not in the index (no commit has them): 1 config file(s): .claude/settings.local.json" in out, out)
    os.remove(os.path.join(d, ".claude", "settings.local.json"))

    with open(os.path.join(d, "a.txt"), "a") as f:
        f.write("staged\n")
    git(d, "add", "a.txt")
    out = run(d); case("staged change: 0 differ (the stated limit: index vs HEAD not checked)",
                       "0 differ" in out and "Staged changes vs HEAD not checked" in out, out)
    git(d, "reset", "-q", "--hard")

    git(d, "update-index", "--assume-unchanged", ".claude/settings.json")
    with open(os.path.join(d, ".claude", "settings.json"), "w") as f:
        f.write('{"hooks":{}}\n')
    hidden = git(d, "status", "--porcelain") == ""
    out = run(d); case("assume-unchanged edit: git status is silent, hookcheck lists it",
                       hidden and "1 differ: .claude/settings.json" in out, out)
    git(d, "update-index", "--no-assume-unchanged", ".claude/settings.json")
    git(d, "checkout", "--", ".claude/settings.json")

    git(d, "update-index", "--index-version", "4")
    out = run(d); case("v4 index clean: 0 differ", "6 tracked, 0 differ" in out, out)
    with open(os.path.join(d, ".claude", "agents", "onetwo.md"), "a") as f:
        f.write("x\n")
    out = run(d); case("v4 index, edit under a shared prefix: names the right file",
                       "1 differ: .claude/agents/onetwo.md" in out, out)
    git(d, "checkout", "--", ".claude/agents/onetwo.md"); git(d, "update-index", "--index-version", "2")

    with open(os.path.join(d, "new.txt"), "w") as f:
        f.write("n\n")
    git(d, "add", "-N", "new.txt")  # intent-to-add: v3 extended flag, no blob
    out = run(d); case("intent-to-add (v3 extended flags): parsed, entry skipped", "0 differ" in out, out)
    git(d, "rm", "-q", "--cached", "new.txt"); os.remove(os.path.join(d, "new.txt"))

    d2 = os.path.join(t, "linkdir"); shutil.copytree(d, d2, symlinks=True)
    other = os.path.join(t, "elsewhere"); shutil.copytree(os.path.join(d2, ".claude", "agents"), other)
    shutil.rmtree(os.path.join(d2, ".claude", "agents")); os.symlink(other, os.path.join(d2, ".claude", "agents"))
    out = run(d2); case("tracked dir swapped for a link out of the repo: flagged, same bytes or not",
                        "(path goes through a link)" in out, out)

    with open(os.path.join(d, ".git", "config"), "a") as f:
        f.write("[core]\n\tfsmonitor = touch PWNED\n")
    out = run(d)
    case("fsmonitor in .git/config: never executed", not os.path.exists(os.path.join(d, "PWNED"))
         and not os.path.exists(os.path.join(os.getcwd(), "PWNED")) and "0 differ" in out, out)

    with open(os.path.join(d, ".git", "index"), "r+b") as f:
        f.truncate(60)
    out = run(d); case("truncated index: unreadable, never '0 differ'", "index unreadable" in out and "0 differ" not in out, out)

    d = os.path.join(t, "sha256"); os.mkdir(d)
    try:
        repo(d, "sha256")
    except subprocess.CalledProcessError:
        print("skip: this git can't make sha256 repos")
    else:
        out = run(d); case("sha256 repo clean: 0 differ", "6 tracked, 0 differ" in out, out)
        with open(os.path.join(d, "b.txt"), "a") as f:
            f.write("x\n")
        out = run(d); case("sha256 repo edited: 1 differ", "1 differ: b.txt" in out, out)

print("\n".join(fail) or f"ok: {len(cases)} cases")
sys.exit(1 if fail else 0)
