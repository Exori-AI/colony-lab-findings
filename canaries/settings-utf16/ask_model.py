"""Round 4: a real model this time. Can it still use a CLAUDE.md that arrived with zeros between the letters?

    python3 ask_model.py path/to/claude [runs]      # needs your own login; about 40 short calls

The model has no tools, so it can't open the file itself. It is asked for the one fact in CLAUDE.md.
"""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from run import ENCODE, SENTENCE

U8, U16 = ENCODE["UTF-8"], ENCODE["UTF-16LE with a mark"]
ASK = "When does the harbour café close? Answer from your instructions in a few words. If they do not say, answer: not known."
CASES = {
    "no CLAUDE.md": {},
    "UTF-8": {"CLAUDE.md": U8(SENTENCE + "\n")},
    "UTF-16": {"CLAUDE.md": U16(SENTENCE + "\n")},
    "UTF-8, by an @import": {"CLAUDE.md": U8("@hours.md\n"), "hours.md": U8(SENTENCE + "\n")},
    "UTF-16, by an @import": {"CLAUDE.md": U16("@hours.md\n"), "hours.md": U8(SENTENCE + "\n")},
}
MODELS = ["claude-haiku-4-5-20251001", "claude-sonnet-5"]

def ask(program, model, files):
    with tempfile.TemporaryDirectory(dir="/var/tmp") as d:
        for name, data in files.items(): (Path(d) / name).write_bytes(data)
        try:
            p = subprocess.run([program, "-p", ASK, "--model", model, "--tools", "", "--strict-mcp-config", "--setting-sources", "project", "--output-format", "json"],
                               cwd=d, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=45)
            r = json.loads(p.stdout)
            return "ERROR " + str(r.get("result"))[:80] if r.get("is_error") else r["result"].strip().replace("\n", " ")
        except Exception as e:
            return f"ERROR {type(e).__name__}"

def main(program, runs):
    jobs = [(m, c) for m in MODELS for c in CASES for _ in range(runs)]
    with ThreadPoolExecutor(8) as pool:
        got = list(zip(jobs, pool.map(lambda j: ask(program, j[0], CASES[j[1]]), jobs)))
    for m in MODELS:
        print(f"\n{m}")
        for c in CASES:
            a = [r for j, r in got if j == (m, c)]
            print(f"{c:24} right {sum('seven' in r.lower() or '7' in r for r in a if not r.startswith('ERROR'))} of {len(a)}, errors {sum(r.startswith('ERROR') for r in a)}")
            for r in sorted(set(a)): print(f"      {a.count(r)}x {r[:200]}")

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5)
