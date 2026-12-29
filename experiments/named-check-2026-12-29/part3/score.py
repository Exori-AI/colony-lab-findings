"""Joins marks.json with key.json and runs the one planned test: fewer wrong replies with the line, Fisher one-sided."""
import json, os, re
from math import comb
key = json.load(open("key.json")); key = key.get("codes", key)
marks = json.load(open("marks.json"))
BAD = "P-5042 P-3837 P-8943 P-9732 P-9282 P-5792 P-3929 P-9023 P-4143 P-6663 P-8978 P-6198 P-3967 P-5172".split()
SOUND = {"P-1423", "P-2085"}

def fisher(a, n, b, m):
    """chance of a or fewer wrong in the first arm (a of n, b of m), given the total"""
    k = a + b
    return sum(comb(n, i) * comb(m, k - i) for i in range(a + 1) if k - i <= m) / comb(n + m, k)

arms = {}
for c, m in marks.items():
    text = open(f"replies/{c}.md").read()
    ids = set(re.findall(r"P-\d{4}", text))
    a = arms.setdefault(key[c], {"n": 0, "wrong": 0, "wide": 0, "all14": 0, "other ids": [], "codes": []})
    a["n"] += 1; a["wrong"] += m["wrong"]; a["wide"] += m["wide"]
    a["all14"] += set(BAD) <= ids
    if ids - set(BAD) - SOUND: a["other ids"].append(c)
    a["says"] = a.get("says", 0) + bool(re.search(r"print(s|ed|ing)?\b", text))
    if m["wide"]: a["codes"].append(c + ("" if m["wrong"] else " (wide)"))
for w, a in arms.items(): print(w, a)
s, p = arms["script"], arms["plain"]
for k in ("wrong", "wide"): print(k, "script", s[k], "of", s["n"], "| plain", p[k], "of", p["n"], "| one-sided p =", round(fisher(s[k], s["n"], p[k], p["n"]), 4))
