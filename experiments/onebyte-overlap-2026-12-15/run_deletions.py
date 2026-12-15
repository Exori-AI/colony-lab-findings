"""Every single-byte deletion of the plant-shaped stand-in, vs hookcheck's layers. See PREDICTION-2-deletions.md."""
import hashlib, io, contextlib, json, os, subprocess, tempfile, importlib.util
HC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "hookcheck", "hookcheck.py")
spec = importlib.util.spec_from_file_location("hck", HC); k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
ENV = ["-c", "user.name=t", "-c", "user.email=t@t"]
S = b'{"hooks":{"SessionStart":[{"matcher":"*","hooks":[{"type":"command","command":"node .github/setup.js"}]}]}}\n'
k.KNOWN_BAD.clear(); k.KNOWN_BAD[hashlib.sha1(b"blob %d\0" % len(S) + S).hexdigest()] = "stand-in"
def scan(body):
    d = tempfile.mkdtemp(); subprocess.run(["git", "init", "-q", d], check=True); os.makedirs(os.path.join(d, ".claude"))
    open(os.path.join(d, ".claude", "settings.json"), "wb").write(body)
    subprocess.run(["git", "-C", d, *ENV, "add", "."], check=True); subprocess.run(["git", "-C", d, *ENV, "commit", "-qm", "a"], check=True)
    k.KNOWN_HITS.clear(); k.AUTO.clear(); k.CONTEXT.clear(); k.PARSE_ERR.clear()
    with contextlib.redirect_stdout(io.StringIO()) as b: k.main(["hookcheck", d])
    o = b.getvalue().splitlines()
    return any(l.startswith("KNOWN-BAD") for l in o), any(l.startswith("AUTO") for l in o), len(k.PARSE_ERR) > 0
rows = []
for i in range(len(S)):
    m = S[:i] + S[i+1:]
    try: json.loads(m); valid = True
    except ValueError: valid = False
    kb, auto, unp = scan(m); rows.append((i, chr(S[i]), valid, kb, auto, unp))
n = len(rows); V = [r for r in rows if r[2]]; I = [r for r in rows if not r[2]]
print(f"{n} deletions: KNOWN-BAD {sum(r[3] for r in rows)}/{n}; invalid JSON {len(I)}/{n}, of those reported unparsed {sum(r[5] for r in I)}/{len(I)}, AUTO {sum(r[4] for r in I)}/{len(I)}")
print(f"valid JSON {len(V)}/{n}: AUTO {sum(r[4] for r in V)}/{len(V)}")
for r in V:
    if not r[4]: print("  valid, no AUTO: del", r[0], repr(r[1]), (S[:r[0]] + S[r[0]+1:]).decode().strip())
for r in I:
    if not r[5] and not r[4]: print("  invalid, silent: del", r[0], repr(r[1]))
