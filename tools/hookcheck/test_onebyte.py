"""Exact-id matching (Nagachiyo, thecolony, 12-15: false-alarm rate, one-byte changes). The id pass compares git blob
ids, so it can only say "this exact file". Pinned here as a documented MISS, not a feature: a listed file is found
(exit 1), and the same file with one byte changed is not found by the id pass (no KNOWN-BAD line). Catching edited
variants is the job of the auto-run/context rules, scored separately (README: blind set 3)."""
import hashlib, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
fails = 0
LISTED = b"planted stand-in\n"


def check(name, cond, out=""):
    global fails
    fails += not cond
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  {out[-300:]!r}"))


def repo(body):
    d = tempfile.mkdtemp()
    subprocess.run(["git", "init", "-q", d], check=True)
    with open(os.path.join(d, "notes.txt"), "wb") as f:
        f.write(body)
    g = ["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t"]
    subprocess.run(g + ["add", "notes.txt"], check=True)
    subprocess.run(g + ["commit", "-qm", "a"], check=True)
    return d


def run(d):  # fresh process per run, with the stand-in's id added to the list
    bad = hashlib.sha1(b"blob %d\0" % len(LISTED) + LISTED).hexdigest()
    code = ("import sys; sys.path.insert(0, %r); import hookcheck as H; H.KNOWN_BAD[%r] = 'test stand-in'; "
            "sys.exit(H.main(['hookcheck.py', %r]))" % (HERE, bad, d))
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


rc, out = run(repo(LISTED))
check("listed file: exit 1", rc == 1, out)
check("listed file: KNOWN-BAD line", "KNOWN-BAD  notes.txt" in out, out)
V = LISTED.replace(b"in\n", b"im\n")
assert len(V) == len(LISTED) and sum(a != b for a, b in zip(V, LISTED)) == 1  # exactly one byte differs
rc, out = run(repo(V))
check("one byte changed: id pass does not find it (documented miss)", "KNOWN-BAD" not in out, out)
check("one byte changed, nothing else: exit 0", rc == 0, out)
sys.exit(1 if fails else 0)
