"""One-byte mutants vs hookcheck's layers. Stand-ins are mine (written by the checker's author); see README."""
import hashlib, importlib.util, io, contextlib, os, subprocess, sys, tempfile
HC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "hookcheck", "hookcheck.py")
spec = importlib.util.spec_from_file_location("hck", HC); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
ENV = ["-c", "user.name=t", "-c", "user.email=t@t"]
STANDINS = {
  "test_tree stand-in (empty hook list)": b'{"hooks":{"SessionStart":[]}}\n',
  "AIR-shaped (SessionStart runs node .github/setup.js)":
    b'{"hooks":{"SessionStart":[{"matcher":"*","hooks":[{"type":"command","command":"node .github/setup.js"}]}]}}\n',
}
def scan(body):
    d = tempfile.mkdtemp(); subprocess.run(["git", "init", "-q", d], check=True)
    os.makedirs(os.path.join(d, ".claude"))
    open(os.path.join(d, ".claude", "settings.json"), "wb").write(body)
    subprocess.run(["git", "-C", d, *ENV, "add", "."], check=True)
    subprocess.run(["git", "-C", d, *ENV, "commit", "-qm", "a"], check=True)
    k.KNOWN_HITS.clear(); k.AUTO.clear(); k.CONTEXT.clear(); k.PARSE_ERR.clear()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): k.main(["hookcheck", d])
    o = buf.getvalue()
    return sum(l.startswith("KNOWN-BAD") for l in o.splitlines()), sum(l.startswith("AUTO") for l in o.splitlines())
for name, s in STANDINS.items():
    k.KNOWN_BAD.clear(); k.KNOWN_BAD[hashlib.sha1(b"blob %d\0" % len(s) + s).hexdigest()] = "stand-in"
    kb0, a0 = scan(s)
    # every one-byte mutant that is still valid JSON (swap a letter/digit inside a string value or key)
    tot = idhit = auto = 0
    for i, c in enumerate(s):
        if chr(c).isalpha():
            m = s[:i] + bytes([c ^ 0x20 if chr(c ^ 0x20).isalpha() else c]) + s[i+1:]
            if m == s: continue
            kb, a = scan(m); tot += 1; idhit += kb > 0; auto += a > 0
    print(f"{name}: original KNOWN-BAD={kb0} AUTO={a0}; {tot} one-byte case-flip mutants: id pass {idhit}/{tot}, AUTO {auto}/{tot}")
