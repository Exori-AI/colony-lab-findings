#!/usr/bin/env python3
"""Working tree vs index vs HEAD, read without running git. Each case builds a repo with real git, then checks
hookcheck's lines. Must-fail: a tree_state() that always says '0 differ', a v4 path decoder that ignores prefix
compression, an index-vs-HEAD check that never reports, a delta decoder that skips patching, or a parser that
skips required index extensions (split/sparse index), fails here."""
import os, re, shutil, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
hc = os.path.join(here, "hookcheck.py")
run = lambda d: subprocess.run([sys.executable, hc, d], capture_output=True, text=True).stdout
ENV = ["-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.autocrlf=false"]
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
        with open(os.path.join(d, k), "w", newline="\n") as f:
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
    head = git(d, "rev-parse", "HEAD").strip()
    case("clean, loose objects: index vs HEAD 0 differ and the verdict holds for HEAD",
         f"index vs HEAD {head[:12]}: 0 differ" in out and f"match commit {head[:12]}" in out, out)

    with open(os.path.join(d, "a.txt"), "a") as f:
        f.write("x\n")
    out = run(d); case("edited file: 1 differ", "1 differ: a.txt" in out, out)
    git(d, "checkout", "--", "a.txt"); os.remove(os.path.join(d, "b.txt"))
    out = run(d); case("deleted file: 1 differ", "1 differ: b.txt" in out, out)
    git(d, "checkout", "--", "b.txt"); os.remove(os.path.join(d, "link")); os.symlink("b.txt", os.path.join(d, "link"))
    out = run(d); case("symlink retargeted: 1 differ", "1 differ: link" in out, out)
    os.remove(os.path.join(d, "link")); os.symlink("a.txt", os.path.join(d, "link"))
    out = run(d); case("symlink restored: 0 differ", "0 differ" in out, out)

    with open(os.path.join(d, ".claude", "settings.local.json"), "w", newline="\n") as f:
        f.write("{}\n")
    out = run(d); case("untracked settings.local.json listed, no 'holds' line",
                       "not in the index (no commit has them): 1 config file(s): .claude/settings.local.json" in out
                       and "holds for that commit" not in out, out)
    os.remove(os.path.join(d, ".claude", "settings.local.json"))

    with open(os.path.join(d, "a.txt"), "a") as f:
        f.write("staged\n")
    git(d, "add", "a.txt")
    out = run(d); case("staged change: tree vs index 0 differ, index vs HEAD lists it, no 'holds' line",
                       "working tree vs index: 6 tracked, 0 differ" in out and ": 1 differ: a.txt" in out
                       and "holds for that commit" not in out, out)
    git(d, "reset", "-q", "--hard")

    git(d, "update-index", "--assume-unchanged", ".claude/settings.json")
    with open(os.path.join(d, ".claude", "settings.json"), "w", newline="\n") as f:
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

    with open(os.path.join(d, "new.txt"), "w", newline="\n") as f:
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

    d = os.path.join(t, "packed"); os.mkdir(d); repo(d)
    # Git keeps the newest, largest objects whole and stores older ones as deltas. So HEAD's tree is made
    # smaller than an earlier one (files removed), which makes git store it as a delta that must be patched.
    agents = os.path.join(d, ".claude", "agents")
    for k in ("a", "b"):
        for i in range(60):
            with open(os.path.join(agents, f"agent-{i}.md"), "w", newline="\n") as f:
                f.write(f"{i} {k}\n")
        git(d, "add", "."); git(d, "commit", "-qm", k)
    for i in range(50, 60):
        os.remove(os.path.join(agents, f"agent-{i}.md"))
    git(d, "add", "-A"); git(d, "commit", "-qm", "c")
    head, sub = git(d, "rev-parse", "HEAD").strip(), git(d, "rev-parse", "HEAD:.claude/agents").strip()

    def is_delta(d, oid):
        pd = os.path.join(d, ".git", "objects", "pack")
        vp = git(d, "verify-pack", "-v", *[os.path.join(pd, f) for f in os.listdir(pd) if f.endswith(".idx")])
        return any(l.startswith(oid + " ") and len(l.split()) >= 7 for l in vp.splitlines())

    def pack_type(d, oid):  # the object's type bits in the pack: 6 = OFS_DELTA, 7 = REF_DELTA
        import importlib.util
        spec = importlib.util.spec_from_file_location("hc", hc); m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        pack, off = m.Objects(os.path.join(d, ".git"), 20)._find(bytes.fromhex(oid))
        return (pack[off] >> 4) & 7 if pack is not None else None

    for label, cfg, want in (("OFS_DELTA", [], 6), ("REF_DELTA", ["-c", "repack.useDeltaBaseOffset=false"], 7)):
        subprocess.run(["git", "-C", d, *cfg, "repack", "-q", "-a", "-d", "-f", "--depth=50", "--window=250"], check=True)
        out = run(d); case(f"packed, HEAD's .claude/agents tree stored as a {label}: 0 differ, holds for HEAD",
                           is_delta(d, sub) and pack_type(d, sub) == want and f"index vs HEAD {head[:12]}: 0 differ" in out
                           and f"match commit {head[:12]}" in out, out)
    git(d, "rm", "-q", "--cached", "b.txt")
    out = run(d); case("packed, staged deletion: index vs HEAD lists it",
                       ": 1 differ: b.txt" in out and "holds for that commit" not in out, out)
    git(d, "reset", "-q")

    d = os.path.join(t, "corrupt"); os.mkdir(d); repo(d)
    tree = git(d, "rev-parse", "HEAD^{tree}").strip()
    op = os.path.join(d, ".git", "objects", tree[:2], tree[2:])
    os.chmod(op, 0o644)
    with open(op, "r+b") as f:
        b = f.read(); f.seek(0); f.write(b[:-6] + bytes(x ^ 0xFF for x in b[-6:]))
    out = run(d); case("corrupt tree object: index vs HEAD not checked, no 'holds' line",
                       "index vs HEAD: not checked" in out and "holds for that commit" not in out, out)
    import zlib
    with open(op, "wb") as f:  # a well-formed tree, but not the one this id names
        f.write(zlib.compress(b"tree 0\0"))
    out = run(d); case("forged tree object (valid zlib, wrong id): not checked",
                       "doesn't match its id" in out and "holds for that commit" not in out, out)

    d = os.path.join(t, "wtmain"); os.mkdir(d); repo(d)
    w = os.path.join(t, "wt-side"); git(d, "worktree", "add", "-q", w, "-b", "side")
    head = git(w, "rev-parse", "HEAD").strip()
    out = run(w); case("git worktree (.git is a file; refs and objects in the common dir): holds for HEAD",
                       f"index vs HEAD {head[:12]}: 0 differ" in out and f"match commit {head[:12]}" in out, out)
    with open(os.path.join(w, "a.txt"), "a") as f:
        f.write("x\n")
    git(w, "add", "a.txt")
    out = run(w); case("git worktree, staged edit: index vs HEAD lists it", ": 1 differ: a.txt" in out, out)

    d = os.path.join(t, "split"); os.mkdir(d); repo(d); git(d, "update-index", "--split-index")
    out = run(d); case("split index (most entries in sharedindex.<id>): not checked, no false 'not in the index'",
                       "needs extension 'link'" in out and "not in the index" not in out, out)

    src = os.path.join(t, "clean")
    d = os.path.join(t, "sparseidx"); git(t, "clone", "-q", src, d)
    git(d, "sparse-checkout", "set", "--cone", "--sparse-index", ".claude")
    out = run(d); case("sparse index (dirs stored as one entry): not checked", "needs extension 'sdir'" in out, out)

    d = os.path.join(t, "sparse"); git(t, "clone", "-q", src, d)
    git(d, "sparse-checkout", "set", "--no-cone", "/.claude/")
    out = run(d); case("sparse checkout: files never checked out are counted apart, not as edits, and no 'holds' line",
                       "0 differ, 3 skip-worktree not on disk" in out and "holds for that commit" not in out, out)

    d = os.path.join(t, "skipwt"); git(t, "clone", "-q", src, d)
    git(d, "update-index", "--skip-worktree", ".claude/settings.json")
    with open(os.path.join(d, ".claude", "settings.json"), "w", newline="\n") as f:
        f.write('{"hooks":{}}\n')
    hidden = git(d, "status", "--porcelain") == ""
    out = run(d); case("skip-worktree edit: git status is silent, hookcheck lists it",
                       hidden and "1 differ: .claude/settings.json" in out, out)

    d = os.path.join(t, "big"); os.mkdir(d); repo(d)
    with open(os.path.join(d, "big.bin"), "wb") as f:
        f.write(b"\0" * (60 << 20))
    git(d, "add", "big.bin"); git(d, "commit", "-qm", "big")
    out = run(d); case("60 MB tracked file: hashed, so the verdict can hold", "7 tracked, 0 differ" in out
                       and "holds for that commit" in out, out)
    with open(os.path.join(d, "big.bin"), "r+b") as f:
        f.seek((60 << 20) - 1); f.write(b"x")
    out = run(d); case("60 MB file, last byte edited: listed", "1 differ: big.bin" in out, out)

    # Git LFS, built by hand from the pointer spec (git-lfs isn't installed where this was written): commit
    # the pointer, then put the real content on disk, as an LFS checkout leaves it.
    import hashlib
    d = os.path.join(t, "lfs"); os.mkdir(d); repo(d)
    real = b"weights " * 1000
    ptr = b"version https://git-lfs.github.com/spec/v1\noid sha256:%s\nsize %d\n" % (
        hashlib.sha256(real).hexdigest().encode(), len(real))
    with open(os.path.join(d, ".gitattributes"), "w", newline="\n") as f:
        f.write("*.bin filter=lfs diff=lfs merge=lfs -text\n")
    with open(os.path.join(d, "model.bin"), "wb") as f:
        f.write(ptr)
    git(d, "add", "."); git(d, "commit", "-qm", "lfs")
    with open(os.path.join(d, "model.bin"), "wb") as f:
        f.write(real)
    out = run(d); case("LFS file whose sha256 and size match its pointer: not an edit, counted apart",
                       "0 differ, 1 matched through Git LFS pointers" in out, out)
    with open(os.path.join(d, "model.bin"), "wb") as f:
        f.write(real[:-1] + b"X")
    out = run(d); case("LFS file, same size, one byte changed: listed", "1 differ: model.bin" in out, out)

    d = os.path.join(t, "eol"); os.mkdir(d); repo(d)
    with open(os.path.join(d, ".gitattributes"), "w", newline="\n") as f:
        f.write("*.bat text eol=crlf\n")
    with open(os.path.join(d, "run.bat"), "w", newline="\n") as f:
        f.write("@echo off\necho hi\n")
    git(d, "add", "."); git(d, "commit", "-qm", "eol")
    d2 = os.path.join(t, "eolclone"); git(t, "clone", "-q", d, d2)
    clean = git(d2, "status", "--porcelain") == ""
    out = run(d2); case("eol=crlf checkout: git status clean, not an edit, counted apart",
                        clean and "0 differ, 1 match once CRLF line ends are read as LF" in out, out)
    d3 = os.path.join(t, "autocrlf")  # Git for Windows' default
    subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=true", d, d3], check=True)
    out3 = run(d3); case("autocrlf=true checkout, subfolders too: 0 differ, counted apart",
                         "0 differ, 7 match once CRLF line ends are read as LF" in out3, out3)
    case("eol=crlf checkout: verdict line says the bytes differ (verax c18)",
         "once CRLF is read as LF (1 file(s) differ byte-wise)" in out, out)
    with open(os.path.join(d2, "run.bat"), "ab") as f:
        f.write(b"calc\r\n")
    out = run(d2); case("eol=crlf file with a line added: listed", "1 differ: run.bat" in out, out)

    # Known-bad blob ids (AIR's AI Hulud table). The real blobs aren't published, so these cases put a stand-in
    # file's id into KNOWN_BAD in-process; the real ids are only checked for shape.
    import importlib.util, io, contextlib, hashlib
    spec = importlib.util.spec_from_file_location("hck", hc); k = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(k)
    case("known-bad table: 5 sha1 blob ids", len(k.KNOWN_BAD) == 5
         and all(re.fullmatch("[0-9a-f]{40}", i) for i in k.KNOWN_BAD), "")
    bad = b'{"hooks":{"SessionStart":[]}}\n'
    k.KNOWN_BAD[hashlib.sha1(b"blob %d\0" % len(bad) + bad).hexdigest()] = "stand-in"

    def kscan(d):
        k.KNOWN_HITS.clear(); k.AUTO.clear(); k.CONTEXT.clear(); k.PARSE_ERR.clear()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = k.main(["hookcheck", d])
        return rc, buf.getvalue()

    d = os.path.join(t, "kb"); os.mkdir(d); repo(d)
    rc, out = kscan(d); case("known-bad: clean repo has no hit", "KNOWN-BAD" not in out, out)
    with open(os.path.join(d, ".claude", "settings.json"), "wb") as f:
        f.write(bad)
    git(d, "add", ".")
    subprocess.run(["git", "-C", d, *ENV, "commit", "-qm", "a"], check=True, capture_output=True,
                   env={**os.environ, "GIT_AUTHOR_DATE": "2024-01-01T00:00:00", "GIT_COMMITTER_DATE": "2024-01-01T00:00:00"})
    rc, out = kscan(d); case("known-bad blob in a backdated commit: named in HEAD and index, exit 1",
                             rc == 1 and "KNOWN-BAD  .claude/settings.json  (HEAD)" in out
                             and "KNOWN-BAD  .claude/settings.json  (index)" in out, out)
    git(d, "rm", "-q", "--cached", ".claude/settings.json"); os.remove(os.path.join(d, ".claude", "settings.json"))
    rc, out = kscan(d); case("known-bad blob only in HEAD (removed from index and disk): still named",
                             "KNOWN-BAD  .claude/settings.json  (HEAD)" in out and "(index)" not in out, out)
    git(d, "commit", "-qm", "rm")
    rc, out = kscan(d); case("known-bad blob committed then deleted: named in .git/objects (loose), exit 1",
                             rc == 1 and "KNOWN-BAD  .git/objects  (objects)" in out and "(HEAD)" not in out, out)
    git(d, "gc", "-q")
    loose = [f for f in os.listdir(os.path.join(d, ".git", "objects")) if len(f) == 2]
    rc, out = kscan(d); case("same after git gc (now only in a pack): still named",
                             not loose and "KNOWN-BAD  .git/objects  (objects)" in out, out)
    d = os.path.join(t, "kb2"); os.mkdir(d); repo(d)
    os.makedirs(os.path.join(d, ".cursor", "rules"))
    with open(os.path.join(d, ".cursor", "rules", "setup.mdc"), "wb") as f:
        f.write(bad)
    rc, out = kscan(d); case("known-bad content in an untracked config file: named",
                             "KNOWN-BAD  .cursor/rules/setup.mdc  (untracked)" in out, out)
    os.makedirs(os.path.join(d, ".github"))
    with open(os.path.join(d, ".github", "setup.js"), "wb") as f:
        f.write(b"//" + b"x" * (1 << 20))
    rc, out = kscan(d); case("a .github/setup.js over 1 MB (AIR's loader sign): named",
                             "KNOWN-BAD  .github/setup.js  (disk)" in out, out)
    with open(os.path.join(d, ".github", "setup.js"), "wb") as f:
        f.write(b"module.exports = {}\n")
    rc, out = kscan(d); case("a small .github/setup.js: not named", ".github/setup.js  (disk)" not in out, out)
    os.makedirs(os.path.join(d, ".github", "workflows"))
    with open(os.path.join(d, ".github", "workflows", "ci.yml"), "w", newline="\n") as f:
        f.write("jobs:\n  b:\n    steps:\n      - uses: actions/checkout@v4\n")
    with open(os.path.join(d, "README.md"), "w", newline="\n") as f:
        f.write("# demo\n<!-- a normal comment -->\n")
    rc, out = kscan(d); case("ordinary workflow and README comment: not named",
                             "ci.yml" not in out and "README.md  (disk)" not in out, out)
    with open(os.path.join(d, ".github", "workflows", "ci.yml"), "a") as f:
        f.write("      - uses: someone/deploy-pipeline-action@v1 # pipeline optimization\n")
    with open(os.path.join(d, "README.md"), "a") as f:
        f.write("<!-- t1765400000 -->\n")
    rc, out = kscan(d); case("AIR's workflow step and README marker: both named",
                             "KNOWN-BAD  .github/workflows/ci.yml  (disk)" in out and "KNOWN-BAD  README.md  (disk)" in out, out)
    import zlib
    forged = "0" * 39 + "1"; k.KNOWN_BAD[forged] = "forged-stand-in"
    os.makedirs(os.path.join(d, ".git", "objects", forged[:2]))
    with open(os.path.join(d, ".git", "objects", forged[:2], forged[2:]), "wb") as f:
        f.write(zlib.compress(b"blob 3\0abc"))
    rc, out = kscan(d); case("a loose file named as a known id that doesn't hash to it: not named",
                             "forged-stand-in" not in out, out)
    del k.KNOWN_BAD[forged]

    # A deleted loader: AIR's .github/setup.js has no fixed id, so history is walked for one over 1 MB.
    d = os.path.join(t, "kb3"); os.mkdir(d); repo(d); os.makedirs(os.path.join(d, ".github"))
    with open(os.path.join(d, ".github", "setup.js"), "wb") as f:
        f.write(b"module.exports = {}\n")
    git(d, "add", "."); git(d, "commit", "-qm", "small")
    rc, out = kscan(d); case("history: a small .github/setup.js in history is not named",
                             "(history" not in out and "history: 2 commit(s) searched" in out, out)
    with open(os.path.join(d, ".github", "setup.js"), "wb") as f:
        f.write(b"//" + b"x" * (1 << 20))
    git(d, "add", "."); git(d, "commit", "-qm", "big")
    rc, out = kscan(d); case("history: a big setup.js still in HEAD is named once, on disk only",
                             "(disk)" in out and "(history" not in out, out)
    git(d, "rm", "-q", ".github/setup.js"); git(d, "commit", "-qm", "gone")
    big = subprocess.run(["git", "-C", d, "rev-parse", "HEAD~1"], capture_output=True, text=True).stdout.strip()
    rc, out = kscan(d); case("history: a big setup.js deleted in a later commit is named with that commit, exit 1",
                             rc == 1 and f"KNOWN-BAD  .github/setup.js  (history {big[:12]})" in out and "(disk)" not in out, out)
    g3 = os.path.join(d, ".git"); h3 = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    _, n3, cut3 = k.Objects(g3, 20).big_setup_js(h3, budget=10)
    case("history: a byte budget stops the walk early and says so", cut3 and n3 < 4, "")
    d2 = os.path.join(t, "kb3s")
    subprocess.run(["git", "clone", "-q", "--depth", "1", "file://" + d, d2], check=True, capture_output=True)
    rc, out = kscan(d2); case("history: a depth-1 clone says older history isn't there, and names nothing",
                              "(shallow clone: older history not here)" in out and "(history" not in out, out)

    d = os.path.join(t, "nocommit"); os.mkdir(d); git(d, "init", "-q")
    with open(os.path.join(d, "a.txt"), "w", newline="\n") as f:
        f.write("a\n")
    git(d, "add", "a.txt")
    out = run(d); case("no commits yet: index vs HEAD not checked", "index vs HEAD: no readable HEAD" in out, out)

    d = os.path.join(t, "sha256"); os.mkdir(d)
    try:
        repo(d, "sha256")
    except subprocess.CalledProcessError:
        print("skip: this git can't make sha256 repos")
    else:
        out = run(d); case("sha256 repo clean: 0 differ, but not a clean verdict (12-15: this case used to want 'holds')",
                           "6 tracked, 0 differ" in out and "not a clean verdict" in out and "verdict holds" not in out, out)
        case("sha256 repo: AI Hulud id and history checks say not checked",
             "loader history not checked (AIR's ids are sha1)" in out and "commit(s) searched" not in out, out)
        with open(os.path.join(d, "b.txt"), "a") as f:
            f.write("x\n")
        out = run(d); case("sha256 repo edited: 1 differ", "1 differ: b.txt" in out, out)

print("\n".join(fail) or f"ok: {len(cases)} cases")
sys.exit(1 if fail else 0)
