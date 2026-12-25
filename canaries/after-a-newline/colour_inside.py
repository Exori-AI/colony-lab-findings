"""What if grep's search word is part of the key? Then the colour codes sit inside it.
Usage: python3 colour_inside.py /path/to/scanners   (gitleaks and betterleaks; made-up keys)"""
import random, subprocess

import ending, run

WORD = {"github": "ghp_", "aws": "AKIA", "stripe": "sk_live", "anthropic": "sk-ant"}


def sed(s, to):
    return subprocess.run(["sed", r"s/\x1b\[[0-9;]*[A-Za-z]/" + to + "/g"], input=s, capture_output=True, text=True).stdout


def both(s):
    return sed(s, "") + sed(s, r"\n")


print("one key per kind;", " then ".join(("gitleaks", "betterleaks")))
for kind in run.KINDS:
    key = getattr(run, kind)(random.Random("s" + kind))[0]
    inside = subprocess.run(["grep", "--color=always", WORD[kind]], input=f'TOKEN="{key}"\n', capture_output=True, text=True).stdout
    glued = f"\x1b[32mINFO\x1b[0m\x1b[1m{key}\x1b[0m\n"
    assert "\x1b" in inside
    for name, s in (("codes inside the key", inside), ("a coloured word, then the key", glued)):
        row = {"as saved": s, "line break": sed(s, r"\n"), "taken out": sed(s, ""), "both": both(s)}
        print(f"{kind:10} {name:30}", "  ".join(f"{k}: " + "".join(ending.go(t, v) for t in ("gitleaks", "betterleaks")) for k, v in row.items()), flush=True)
