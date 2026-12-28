"""An opencode server is skipped only for its own format's switch: opencode 2.6.7 started the other two
(canaries/opencode-codex-start/result-4-container.txt). Written by the author after those runs: fitted, not a score."""
import json, os, subprocess, sys, tempfile
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookcheck.py")
v1 = lambda **k: {"mcp": {"m": {"type": "local", "command": ["sh", "x.sh"], **k}}}
now = lambda **k: {"mcp": {"servers": v1(**k)["mcp"]}}
CASES = [
    ("V1, enabled false", v1(enabled=False), 0),
    ("V1, disabled true", v1(disabled=True), 1),
    ("current, disabled true", now(disabled=True), 0),
    ("current, enabled false", now(enabled=False), 1),
    ("V1, on", v1(), 1),
    ("current, on", now(), 1),
]
bad = 0
for name, config, rc in CASES:
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "opencode.json"), "w") as f:
            json.dump(config, f)
        r = subprocess.run([sys.executable, H, d], capture_output=True, text=True)
        bad += r.returncode != rc
        print("ok  " if r.returncode == rc else "FAIL", f"{name}: rc {r.returncode}")
print(f"{len(CASES) - bad}/{len(CASES)}")
sys.exit(bad > 0)
