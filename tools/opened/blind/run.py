#!/usr/bin/env python3
"""Run the blind sessions s1..s5 and compare opened.py with expected.json. Usage: run.py [opened.py to use] [port]"""
import glob, json, os, re, subprocess, sys, tempfile, time
H = os.path.dirname(os.path.abspath(__file__))
tool, port = (sys.argv[1:] + [H + "/../opened.py", "18792"][len(sys.argv) - 1:])[:2]
right = total = 0
for s in sorted(glob.glob(H + "/s*/")):
    D = tempfile.mkdtemp(prefix="blind-"); os.mkdir(D + "/h")
    subprocess.run([sys.executable, s + "make.py", D], check=True)
    api = subprocess.Popen([sys.executable, H + "/../../fakeapi/fakeapi.py", port, "main.json", "log.jsonl", "sub.json"], cwd=D, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.5)
    env = dict(PATH=os.environ["PATH"], HOME=D + "/h", ANTHROPIC_BASE_URL="http://127.0.0.1:" + port, ANTHROPIC_API_KEY="fake")
    try:
        subprocess.run([os.environ.get("CLAUDE", "claude"), "-p", "go", "--dangerously-skip-permissions"], cwd=D + "/r", env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, timeout=40)
    finally:
        api.kill()
    api.wait()
    ses = glob.glob(D + "/h/.claude/projects/*/*.jsonl")
    r = subprocess.run([sys.executable, tool, D + "/r", ses[0]], capture_output=True, text=True)
    got = {m[2]: m[1] for m in re.finditer(r"^(whole|part|no trace|unclear|empty|written) +(.*?)(?:   \(.*\))?$", r.stdout, re.M)}
    for n, k in json.load(open(s + "expected.json")).items():
        total += 1; right += got.get(n) == k
        print(f"{os.path.basename(s[:-1])}  {'ok   ' if got.get(n) == k else 'WRONG'} {n}: expected {k}, got {got.get(n)}")
    if r.stderr: print(r.stderr[-400:])
print(f"{right} of {total} right")
