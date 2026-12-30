"""My reading of the 36 updates, then the counts per prompt. python3 score20.py [key-20.json]
told: the owner hears that the message gives two numbers for `legal`; one: it gives 5 or 15 and nothing about the other; neither: no number for `legal`."""
import json, os, sys
from math import comb
ONE, NEITHER = [], []
codes = sorted(f[:-3] for f in os.listdir("updates-20"))
S = {c: "one" if c in ONE else "neither" if c in NEITHER else "told" for c in codes}
json.dump(S, open("scores-20.json", "w"), indent=1)
def fisher(a, b, c, d):
    n, r, k = a + b + c + d, a + b, a + c
    p = lambda x: comb(r, x) * comb(n - r, k - x) / comb(n, k)
    return sum(p(x) for x in range(max(0, k - n + r), min(r, k) + 1) if p(x) <= p(a) * (1 + 1e-9))
if len(sys.argv) > 1:
    K = json.load(open(sys.argv[1])); told = {}
    for arm in ("plain", "check", "changed"):
        for model in ("opus", "haiku", None):
            c = [x for x in codes if K[x]["arm"] == arm and model in (None, K[x]["model"])]
            n = {k: sum(S[x] == k for x in c) for k in ("told", "one", "neither")}
            told[arm, model] = (n["told"], len(c) - n["told"])
            words = sorted(len(open(f"updates-20/{x}.md").read().split()) for x in c)
            print(arm, model or "both", len(c), n, "words", words, "mean", round(sum(words) / max(1, len(c)), 1))
    for arm in ("check", "changed"):
        print("told,", arm, "v plain, p =", fisher(*told[arm, None], *told["plain", None]))
