#!/usr/bin/env python3
"""Offline: "npm says there is no such package" and "npm didn't answer" are different things, and so are "no npx call" and "file not read".
Written before the fix, after a run with the registry down said "anyone can register it" about a package that exists (29 Dec)."""
import contextlib, io, os, subprocess, sys, tempfile, types
import npx_shadow as ns
E404 = '{"error": {"code": "E404", "summary": "Not Found"}}'
def npm(answers):
    def run(cmd, **k):
        rc, out = answers[cmd[2]]
        if rc == "slow": raise subprocess.TimeoutExpired(cmd, 60)
        if rc == "none": raise FileNotFoundError(cmd[0])
        return types.SimpleNamespace(returncode=rc, stdout=out, stderr="")
    return run
A = '{"name": "foo", "bin": {"foo": "x"}, "maintainers": ["a <a@x>"], "time.created": "2016-01-01"}'
DOC = b"`npx foo`\n"; X = ("--expect-pkg", "pkg")
CASES = [  # name, bytes of the doc (None: no such file), npm's answers, extra args, exit code, text in the output, text that must not be there
    ("no such package", DOC, {"foo": (1, E404)}, (), 1, "FREE", "UNSURE"),
    ("registry down", DOC, {"foo": (1, '{"error": {"code": "ECONNREFUSED"}}')}, (), 3, "UNSURE", "FREE"),
    ("npm too slow", DOC, {"foo": ("slow", "")}, (), 3, "UNSURE", "FREE"),
    ("npm not installed", DOC, {"foo": ("none", "")}, (), 3, "UNSURE", "FREE"),
    ("expected package not answered", DOC, {"foo": (0, A), "pkg": (1, "")}, X, 3, "UNSURE", "SHADOW"),
    ("one free, one unsure", b"`npx foo` `npx bar`\n", {"foo": (1, E404), "bar": (1, "")}, (), 1, "UNSURE", "SHADOW"),
    ("owned by someone else", DOC, {"foo": (0, A), "pkg": (0, '{"maintainers": ["b <b@x>"]}')}, X, 1, "SHADOW", "UNSURE"),
    ("UTF-16 with the mark is read", "`npx foo`\n".encode("utf-16"), {"foo": (1, E404)}, (), 1, "FREE", "not read"),
    ("UTF-16 without the mark", "`npx foo`\n".encode("utf-16-le"), {}, (), 3, "not read", "FREE"),
    ("UTF-8 with a mark before the fence", b"\xef\xbb\xbf```\nnpx foo\n```\n", {"foo": (1, E404)}, (), 1, "FREE", "not read"),
    ("no such file", None, {}, (), 3, "not read", "FREE"),
    ("no npx call in it", b"hello\n", {}, (), 0, "no npx call", "not read"),
]
bad, real = 0, subprocess.run
for name, data, answers, args, want, say, no in CASES:
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "doc.md")
        if data is not None: open(p, "wb").write(data)
        ns.subprocess.run = npm(answers); out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out): rc = ns.main([p, *args])
        except BaseException as e: rc = type(e).__name__
        ns.subprocess.run = real
    ok = rc == want and say in out.getvalue() and no not in out.getvalue(); bad += not ok
    print("PASS" if ok else "FAIL", name, "exit", rc)
print(f"{len(CASES) - bad}/{len(CASES)}"); sys.exit(bool(bad))
