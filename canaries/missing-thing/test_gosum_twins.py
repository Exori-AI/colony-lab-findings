"""Cases for gosum_twins.py, written after it (I'd run three by hand). Live requests to OSV. Usage: python3 test_gosum_twins.py"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
S = "github.com/Sirupsen/logrus"; T = "github.com/BurntSushi/toml"
CASES = [  # file text, exit code wanted, text wanted in the output
    (f"{S} v1.0.0 h1:x=\n{S} v1.0.0/go.mod h1:x=\n", 1, "1 of 1 modules"),
    # only the go.mod hash is there, as for a version the build looked at and didn't use
    (f"{S} v0.11.5/go.mod h1:x=\n", 1, f"{S} v0.11.5"),
    (f"{T} v1.0.0 h1:x=\ngithub.com/sirupsen/logrus v1.0.0 h1:x=\n", 0, "0 of 2 modules; paths with a capital: 1"),
    # a commit instead of a release
    (f"{S} v0.0.0-20170101000000-abcdefabcdef h1:x=\n", 1, "1 of 1"),
    (f"module x\n\nrequire {S} v1.0.0\n", 1, "1 of 1"),
    (f"module x\n\nrequire (\n\t{S} v1.0.0 // indirect\n)\n", 1, "1 of 1"),
    # nothing is required here, only sent elsewhere or shut out
    (f"module x\n\nrequire {T} v1.0.0\n\nreplace (\n\t{S} v1.0.0 => github.com/sirupsen/logrus v1.9.3\n)\nexclude {S} v1.0.1\n", 0, "0 of 1"),
    # commented out
    (f"module x\n\nrequire {T} v1.0.0\n// require {S} v1.0.0\n", 0, "0 of 1"),
    ("module x\n\ngo 1.26\n", 2, "no modules"),
    # no network must not look like a clean file
    (f"DEAD{S} v1.0.0 h1:x=\n", 4, "NO ANSWER"),
]
bad = 0
for text, want, says in CASES:
    env = dict(os.environ)
    if text.startswith("DEAD"): text = text[4:]; env["https_proxy"] = "http://127.0.0.1:9"
    with tempfile.NamedTemporaryFile("w", suffix=".sum", delete=False) as f: f.write(text)
    r = subprocess.run([sys.executable, os.path.join(HERE, "gosum_twins.py"), f.name], capture_output=True, text=True, env=env); os.unlink(f.name)
    ok = r.returncode == want and says in r.stdout; bad += not ok
    print("ok  " if ok else "FAIL", want, r.returncode, (r.stdout + r.stderr).strip()[-160:].replace("\n", " | "))
sys.exit(bool(bad))
