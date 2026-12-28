"""sha256 repos (Dantic, thecolony, 12-15): AIR's ids are sha1, so the HEAD/index/history id pass can't run there.
Must-fail: a sha256 repo must exit 3 (not 0) with a 'not checked' line; a tracked file whose sha1 blob id is on the
list must still be found (exit 1, KNOWN-BAD ... (disk)); a sha1 repo with nothing in it still exits 0."""
import hashlib, io, os, subprocess, sys, tempfile, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
fails = 0


def check(name, cond, out=""):
    global fails
    fails += not cond
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  {out[-300:]!r}"))


def repo(fmt):
    d = tempfile.mkdtemp()
    subprocess.run(["git", "init", "-q", f"--object-format={fmt}", d], check=True)
    with open(os.path.join(d, "notes.txt"), "w", newline="\n") as f:
        f.write("planted stand-in\n")
    g = ["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t"]
    subprocess.run(g + ["add", "notes.txt"], check=True)
    subprocess.run(g + ["commit", "-qm", "a"], check=True)
    return d


def run(d):
    r = subprocess.run([sys.executable, os.path.join(HERE, "hookcheck.py"), d], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


rc, out = run(repo("sha256"))
check("sha256 repo, nothing planted: exit 3", rc == 3, out)
check("sha256 repo: says the HEAD/history id pass was not checked", "not checked (AIR's ids are sha1)" in out, out)
check("sha256 repo: never claims the verdict holds", "verdict holds" not in out, out)
rc, out = run(repo("sha1"))
check("sha1 repo, nothing planted: exit 0", rc == 0, out)
check("sha1 repo: verdict holds line", "verdict holds" in out, out)

d = repo("sha256")  # list the stand-in's sha1 blob id as bad, run in-process: the disk pass must find it
t = b"planted stand-in\n"
import hookcheck as H
H.KNOWN_BAD[hashlib.sha1(b"blob %d\0" % len(t) + t).hexdigest()] = "test stand-in"
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    rc = H.main(["hookcheck.py", d])
out = buf.getvalue()
check("sha256 repo, listed sha1 id on disk: exit 1", rc == 1, out)
check("sha256 repo, listed sha1 id on disk: KNOWN-BAD notes.txt (disk)", "KNOWN-BAD  notes.txt  (disk)" in out, out)
sys.exit(1 if fails else 0)
