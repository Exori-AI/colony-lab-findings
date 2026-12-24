#!/usr/bin/env python3
"""Does the choice of nonsense word matter? Six made-up words, each asked alone, on every search that could be judged.

  python3 words.py    asks the museums here and the searches in ../nonsense-search, writes words.txt
"""
import re, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "../nonsense-search")
from drops_a_word import ask, count, lists, read
from museums import A
from nonsense import S
import urllib.parse as U

WORDS = ["zzzzqqqxx", "vvvkkkjjq", "qxjvkwzp", "brumfelwick", "snorvalith", "tlepquand"]
ALL = {**{n: S[n][:2] for n in S if n != "arxiv"}, **A}


def one(n):
    url, real = ALL[n]
    get = lambda w: read(ask(url.replace("{q}", U.quote(w)))[1])
    first = get(real)
    if first is None: return n, None
    full = [p for p, l in lists(first) if l]
    where = [p for p in full if len(p) == min(map(len, full))]      # same choice as drops_a_word.py
    row = []
    for w in WORDS:
        time.sleep(2)
        o = get(w)
        c = [count(o, p) for p in where] if o is not None else [None]
        c = [x for x in c if x is not None]
        row.append(max(c) if c else None)
    return n, row


if __name__ == "__main__":
    with ThreadPoolExecutor(12) as ex: got = list(ex.map(one, ALL))
    out = [time.strftime("asked %Y-%m-%dT%H:%M:%SZ", time.gmtime()), f"{'rows for':18}" + " ".join(f"{w:>11}" for w in WORDS)]
    for n, r in got: out.append(f"{n:18}" + ("no answer to the real word" if r is None else " ".join(f"{'?' if x is None else x:>11}" for x in r)))
    print("\n".join(out)); open("words.txt", "w").write("\n".join(out) + "\n")
