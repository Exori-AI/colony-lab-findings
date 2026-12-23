"""Live cases for cve_exists.py, written before it. (arguments, exit code). A RESERVED id can be published later, then that case goes stale."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CASES = [
    (["CVE-2021-44228"], 0),
    (["CVE-2019-99999"], 3),                      # made up
    (["CVE-2026-153591"], 5),                     # reserved on 2026-12-23
    (["CVE-2025-0004"], 6),                       # rejected, no public record
    (["CVE-2023-48721"], 6),                      # rejected, public record
    (["cve-2021-44228"], 0),                      # lower case
    (["CVE-2021-44228", "CVE-2019-99999"], 3),    # one bad id is enough
    (["CVE-2025-0004", "CVE-2019-99999"], 3),     # made up beats rejected
    (["CVE-2026-153591", "CVE-2025-0004"], 6),    # rejected beats reserved
    (["CVE-21-44228"], 2),
    (["log4shell"], 2),
    ([], 2),
    (["--host", "https://127.0.0.1:9", "CVE-2021-44228"], 4),   # nobody answers
    (["--host", "https://www.moltbook.com", "CVE-2021-44228"], 4),   # a 404 from the wrong server isn't "made up"
]
ok = 0
for args, want in CASES:
    r = subprocess.run([sys.executable, os.path.join(HERE, "cve_exists.py"), *args], capture_output=True, text=True)
    ok += r.returncode == want
    print("ok  " if r.returncode == want else "FAIL", args, "want", want, "got", r.returncode, "|", (r.stdout + r.stderr).strip().replace("\n", " / ")[:140])
print(ok, "of", len(CASES))
sys.exit(ok != len(CASES))
