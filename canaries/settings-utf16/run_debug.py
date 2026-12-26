"""Round 7: an import line that brings in nothing. Does the tool say so, at least when you ask it to debug?

    python3 run_debug.py claude=package/claude gemini=path/to/gemini

The instruction file (CLAUDE.md, GEMINI.md) is one line, `@hours.md`. Three cases: it works, the line is saved as UTF-16LE with a mark, and the line is
in UTF-8 but hours.md isn't there. Each is run plainly and with the tool's debug flag. "told" means a line about the import that the working case doesn't print.
Codex and opencode are left out: I know of no import line for their AGENTS.md. Exit 0 if each row matched its guess, 1 if not, 2 if a control failed.
"""
import os, re, sys, tempfile
import run, run_others
from run import ENCODE, SENTENCE
from run_files import state

U8, U16 = ENCODE["UTF-8"], ENCODE["UTF-16LE with a mark"]
CASES = {"it works": (U8, True), "the line in UTF-16": (U16, True), "hours.md isn't there": (U8, False)}
# tool, case: did the sentence arrive, told plainly, told with the debug flag, does the model get a note that the import failed
GUESS = {
    ("claude", "it works"): ("whole", "-", "-", "-"),
    ("claude", "the line in UTF-16"): ("not at all", "-", "-", "-"),
    ("claude", "hours.md isn't there"): ("not at all", "-", "-", "-"),
    ("gemini", "it works"): ("whole", "-", "-", "-"),
    ("gemini", "the line in UTF-16"): ("not at all", "-", "-", "-"),
    ("gemini", "hours.md isn't there"): ("not at all", "-", "told", "note"),
}
ABOUT = ("hours", "h\0o\0u\0r\0s", "import", "claude.md", "gemini.md", "utf-16", "encoding")

def go(tool, program, encode, there, debug):
    """Returns (what the model was sent, every line the tool printed or logged)."""
    hours = U8(SENTENCE + "\n")
    if tool == "claude":
        with tempfile.TemporaryDirectory() as d:
            log = f"{d}/debug.txt"
            r = run.start(program, [*run.GO, *(["--debug-file", log] if debug else [])], files=[("work/CLAUDE.md", encode("@hours.md\n")), *([("work/hours.md", hours)] if there else [])])
            return r["sent"], r["out"] + r["err"] + (open(log, errors="replace").read().splitlines() if os.path.exists(log) else [])
    name, args = run_others.TOOLS["gemini"]
    run_others.TOOLS["gemini"] = (name, ["--debug", *args] if debug else args)
    write = run_others.Path.write_bytes
    def both(path, data):  # start() writes GEMINI.md; put hours.md next to it
        if path.name == name and there: write(path.parent / "hours.md", hours)
        return write(path, data)
    run_others.Path.write_bytes = both
    try: return run_others.start("gemini", program, encode("@hours.md\n"))
    finally: run_others.TOOLS["gemini"], run_others.Path.write_bytes = (name, args), write

def plain(line):  # drop times, ids and temporary folders, so two runs can be compared
    return re.sub(r"\d+", "0", re.sub(r"/(var/)?tmp/\w+", "~", re.sub(r"[0-9a-f-]{16,}", "ID", line)))

def main(args):
    status = 0
    for tool, program in (a.split("=", 1) for a in args):
        print(f"\n{tool:22} {'the sentence':12} {'plain':6} {'debug':6} {'to the model':12} lines logged")
        works = {}
        for case, (encode, there) in CASES.items():
            got = {debug: go(tool, program, encode, there, debug) for debug in (False, True)}
            if case == "it works": works = {d: {plain(l) for l in got[d][1]} for d in got}
            new = {d: [l for l in got[d][1] if any(w in l.lower() for w in ABOUT) and plain(l) not in works[d]] for d in got}
            note = "note" if re.search(r"import failed|failed to import|could not import", got[False][0], re.I) else "-"
            row = (state(got[False][0]), *("told" if new[d] else "-" for d in (False, True)), note)
            if case == "it works" and row[0] != "whole" or not got[False][0] or len(got[True][1]) <= len(got[False][1]): status = 2
            wrong = "" if row == GUESS[tool, case] else "   WRONG GUESS: " + " ".join(GUESS[tool, case])
            if wrong: status = max(status, 1)
            print(f"{case:22} {row[0]:12} {row[1]:6} {row[2]:6} {row[3]:12} {len(got[True][1])}{wrong}")
            for d in new:
                for l in new[d][:12]: print(f"      {'debug' if d else 'plain'}: {l[:300]!r}")
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
