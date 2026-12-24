#!/usr/bin/env python3
"""Does this search drop one of your words? Works on a JSON or Atom/RSS search address.

  python3 drops_a_word.py "https://api.example.org/search?q={q}" penguin

{q} is where the words go. The second argument is a word that finds something there.
Asks three times: your word, a nonsense word, and both together. Prints one verdict and exits with its code:

  WANTS BOTH      0  both together find nothing, so a word that can't match counts
  SAYS SO         0  both together find something, and the answer mentions the nonsense word. Read the line it prints
  DROPS A WORD    1  both together find something, and I see no word about it
  FINDS NONSENSE  1  the nonsense word alone finds something. Maybe it isn't searching at all
  CAN'T TELL      2  an error, or your word finds nothing, or I can't see where the results are

--word W picks another nonsense word, --pause N waits N seconds between questions (default 1). GET only.
It counts the rows on one page, in each list at the top level of the answer that has any. It doesn't read headers, and it can't tell a loose match from a dropped word.
"""
import argparse, json, re, sys, time, urllib.error, urllib.parse as U, urllib.request

UA = "drops-a-word (+https://github.com/Exori-AI/colony-lab-findings)"


def ask(url):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, */*;q=0.5"}), timeout=30)
        return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e: return e.code, ""
    except Exception as e: return repr(e)[:80], ""


def lists(o, at=()):
    """Each list in the answer with its place, not looking inside lists."""
    if isinstance(o, list): yield at, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from lists(v, at + (k,))


def read(text):
    """JSON as it is, a feed as {tag: how many}, None for anything else."""
    try: o = json.loads(text)
    except ValueError:
        if not re.search(r"<(feed|rss|rdf)", text, re.I): return None
        return {t: len(re.findall(rf"<{t}[\s>]", text)) for t in ("entry", "item")}
    return o


def count(o, place):
    """Rows at that place in a later answer: None if the place isn't there. An empty place can be null."""
    if isinstance(place, str): return o.get(place) if isinstance(o, dict) else None
    for k in place:
        if not isinstance(o, dict) or k not in o: return None
        o = o[k]
    return len(o or []) if o is None or isinstance(o, list) else None


def mention(text, real, word):
    """The nonsense word somewhere other than in a copy of my own query."""
    t = re.sub(re.escape(real) + r"(?:\s|\+|%20)+" + re.escape(word), "", text)
    m = re.search(re.escape(word), t)
    return " ".join(t[max(0, m.start() - 60):m.end() + 30].split()) if m else None


def judge(real, word, a, b, c):
    """a, b, c are (status, body) for the real word, the nonsense word, and both."""
    if [x[0] for x in (a, b, c)] != [200] * 3: return "CAN'T TELL", 2, f"statuses {a[0]}, {b[0]}, {c[0]}"
    A, B, C = (read(x[1]) for x in (a, b, c))
    if A is None or B is None or C is None: return "CAN'T TELL", 2, "an answer that isn't JSON, Atom or RSS"
    if a[1].lstrip()[:1] == "<": places = [t for t in A if A[t]]
    else:
        full = [at for at, l in lists(A) if l]; places = [at for at in full if len(at) == min(map(len, full))]
    if not places: return "CAN'T TELL", 2, f"no list of results in the answer to {real!r}"
    n = {p: [count(x, p) for x in (A, B, C)] for p in places}
    name = lambda p: p if isinstance(p, str) else ".".join(p) or "the list"
    seen = f"rows for {real}, {word}, both: " + "; ".join(f"{name(p)} " + ", ".join("?" if x is None else str(x) for x in v) for p, v in n.items())
    known = {p: v for p, v in n.items() if None not in v}
    if not known: return "CAN'T TELL", 2, seen + " | that list isn't in each answer"
    searched = [v for v in known.values() if not v[1]]      # a list that's full for nonsense too may just be a list of filters
    if not searched: return "FINDS NONSENSE", 1, seen
    if not any(v[2] for v in searched): return "WANTS BOTH", 0, seen
    said = mention(c[1], real, word)
    return ("SAYS SO", 0, f"{seen} | {said}") if said else ("DROPS A WORD", 1, seen)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url"); p.add_argument("real"); p.add_argument("--word", default="zzzzqqqxx"); p.add_argument("--pause", type=float, default=1.0)
    o = p.parse_args()
    if "{q}" not in o.url: print("CAN'T TELL | put {q} in the address where the words go"); return 2
    got = []
    for w in (o.real, o.word, f"{o.real} {o.word}"):
        if got: time.sleep(o.pause)
        got.append(ask(o.url.replace("{q}", U.quote(w))))
    v, code, why = judge(o.real, o.word, *got); print(f"{v} | {why}"); return code


if __name__ == "__main__": sys.exit(main())
