#!/usr/bin/env python3
"""Run cases.py's session in a real Claude Code against ../fakeapi (no login, no model), compare opened.py with EXPECTED.txt,
then break opened.py on purpose and see whether the comparison notices. Usage: test.py [port]   CLAUDE=<path> tests another version"""
import glob, os, re, subprocess, sys, tempfile, time
H = os.path.dirname(os.path.abspath(__file__)); port = sys.argv[1] if len(sys.argv) > 1 else "18791"
CLI = os.environ.get("CLAUDE", "claude")
D = tempfile.mkdtemp(prefix="opened-"); os.mkdir(D + "/h")
subprocess.run([sys.executable, H + "/cases.py", D], check=True)
api = subprocess.Popen([sys.executable, H + "/../fakeapi/fakeapi.py", port, "main.json", "log.jsonl", "sub.json"], cwd=D, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.5)
env = dict(PATH=os.environ["PATH"], HOME=D + "/h", ANTHROPIC_BASE_URL="http://127.0.0.1:" + port, ANTHROPIC_API_KEY="fake")
try:
    subprocess.run([CLI, "-p", "@attached.py go", "--dangerously-skip-permissions"], cwd=D + "/r", env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, timeout=40)
finally:
    api.kill()
print(subprocess.run([CLI, "--version"], capture_output=True, text=True).stdout.strip())
want = dict(re.findall(r"^(\S+\.(?:py|png|bin)) +(whole|part|no trace|unclear|empty|written)\b", open(H + "/EXPECTED.txt").read(), re.M))
ses = glob.glob(D + "/h/.claude/projects/*/*.jsonl")[0]


def run(src):
    open(D + "/t.py", "w").write(src)
    r = subprocess.run([sys.executable, D + "/t.py", D + "/r", ses], capture_output=True, text=True)
    got = {m[2]: m[1] for m in re.finditer(r"^(whole|part|no trace|unclear|empty|written) +(\S+)", r.stdout, re.M)}
    return [f"{n}: expected {k}, got {got.get(n)}" for n, k in want.items() if got.get(n) != k] + ([] if r.returncode == 20 else [f"exit {r.returncode}"])


src = open(H + "/opened.py").read(); bad = run(src)
print(f"{len(want)} files, not as expected: {len(bad)}", *bad, sep="\n  ")
log = open(ses).read(); mark = '{"type":"system","subtype":"compact_boundary","timestamp":"2026-12-30T14:39:53.189Z"}\n'
said = []
for k in (0, 2):
    open(ses, "w").write(log + mark * k)
    said.append("compacted 2 time(s), last at 2026-12-30T14:39:53.189Z" in subprocess.run([sys.executable, H + "/opened.py", D + "/r", ses], capture_output=True, text=True).stdout)
open(ses, "w").write(log); missed = said != [False, True]
print("compactions, two marks put into the session by hand: " + ("NOT REPORTED RIGHT" if missed else "reported, and none reported without them"))
two = ses[:-6] + "-b.jsonl"
def ask(*more): return subprocess.run([sys.executable, H + "/opened.py", D + "/r", *more], capture_output=True, text=True, env={**env, "CLAUDE_CONFIG_DIR": D + "/h/.claude"})
one = ask(); open(two, "w").write(log); no, last, named = ask(), ask("--last"), ask(ses); os.remove(two)
pick = [one.returncode == 20, no.returncode == 2 and not no.stdout, last.returncode == 20 and two + ", picked by me" in last.stdout, named.returncode == 20 and "picked" not in named.stdout]
missed += not all(pick)
print("one session taken, two refused, --last and a named one taken: " + ("as expected" if all(pick) else f"NOT AS EXPECTED {pick}"))
for name, a, b in (("subagents not read", '[path] + glob.glob(glob.escape(path[:-6]) + "/subagents/**/*.jsonl", recursive=True)', "[path]"),
                   ("@files not read", 'a.get("type") == "file"', 'a.get("type") == "none"'),
                   ("a refused Read counts", 'elif b.get("is_error"):', 'elif b.get("is_error") and name != "Read":'),
                   ("shell output ignored", "back = set(), out.copy()", "back = set(), collections.Counter()"),
                   ("a name in a command is a read", 'return "unclear",', 'return "whole",'),
                   ("any Read is a whole Read", "if both == n:", "if both == n or by_read:")):
    if src.count(a) != 1: sys.exit(f"cannot break it: {name}")
    b2 = run(src.replace(a, b)); missed += not b2
    print(f"broken on purpose, {name}: " + (f"CAUGHT ({len(b2)})" if b2 else "NOT CAUGHT"))
sys.exit(1 if bad or missed else 0)
