"""Round 2: other text files Claude Code reads for you, saved as UTF-16LE with a mark. Does what's in them reach the model?

    python3 run_files.py package/claude

Each kind of file is run twice, in UTF-8 (the control) and in UTF-16. Exit 0 if each row matched its guess, 1 if not, 2 if a control failed.
"""
import json, os, sys
from run import ENCODE, GO, SENTENCE, start

U8, U16 = ENCODE["UTF-8"], ENCODE["UTF-16LE with a mark"]
NOTE = f"---\nname: harbour\ndescription: {SENTENCE}\n---\nOpen the gate.\n"
# kind: (the file saved in both ways, its text, files that stay UTF-8, my guess for UTF-16)
KINDS = {
    "@import in CLAUDE.md": ("work/CLAUDE.md", "@hours.md\n", [("work/hours.md", U8(SENTENCE + "\n"))], "not at all"),
    "a file CLAUDE.md imports": ("work/hours.md", SENTENCE + "\n", [("work/CLAUDE.md", U8("@hours.md\n"))], "broken"),
    "a rule in rules/": ("config/rules/hours.md", SENTENCE + "\n", [], "broken"),
    "a skill's description": ("config/skills/harbour/SKILL.md", NOTE, [], "broken"),
    "an agent's description": ("config/agents/harbour.md", NOTE, [], "not at all"),
}

def state(sent):
    return "whole" if SENTENCE in sent else "broken" if "closes at seven" in sent or "c\\u0000l\\u0000o" in sent else "not at all"

def main(program):
    status = 0
    print(f"{'the file':28} {'UTF-8':12} {'UTF-16':12} printed by -p, by doctor")
    for kind, (path, text, others, guess) in KINDS.items():
        a, b = (start(program, GO, files=[(path, e(text)), *others]) for e in (U8, U16))
        c, d = (start(program, ["doctor"], files=[(path, e(text)), *others]) for e in (U8, U16))
        told = [l for l in b["err"] if l not in a["err"]], [l for l in d["out"] + d["err"] if l not in c["out"] + c["err"]]
        got = state(b["sent"])
        if state(a["sent"]) != "whole": status = 2
        wrong = "" if got == guess and not any(told) else f"   WRONG GUESS: {guess}, nothing printed"
        if wrong: status = max(status, 1)
        print(f"{kind:28} {state(a['sent']):12} {got:12} {', '.join('told' if t else '-' for t in told)}{wrong}")
        for t in told:
            for l in t: print("      " + l[:300])
    return status

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
