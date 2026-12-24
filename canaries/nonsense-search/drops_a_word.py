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
It counts the rows on one page. It doesn't read headers, and it can't tell a loose match from a dropped word.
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


def rows(text, place=None):
    """(place, number of rows). Without a place it picks one: the least nested list, the longest if there are several."""
    try: o = json.loads(text)
    except ValueError:
        if not re.search(r"<(feed|rss|rdf)", text, re.I): return None, 0
        count = {t: len(re.findall(rf"<{t}[\s>]", text)) for t in ([place] if place else ["entry", "item"])}
        t = max(count, key=count.get)
        return (t, count[t]) if place or count[t] else (None, 0)
    if place is None:
        found = [(len(at), -len(l), at) for at, l in lists(o) if l]
        return (min(found)[2], -min(found)[1]) if found else (None, 0)
    if isinstance(place, str): return None, 0
    for k in place:
        if not isinstance(o, dict) or k not in o: return None, 0
        o = o[k]
    return (place, len(o or [])) if o is None or isinstance(o, list) else (None, 0)


def mention(text, real, word):
    """The nonsense word somewhere other than in a copy of my own query."""
    t = re.sub(re.escape(real) + r"(?:\s|\+|%20)+" + re.escape(word), "", text)
    m = re.search(re.escape(word), t)
    return " ".join(t[max(0, m.start() - 60):m.end() + 30].split()) if m else None


def judge(real, word, a, b, c):
    """a, b, c are (status, body) for the real word, the nonsense word, and both."""
    if [x[0] for x in (a, b, c)] != [200] * 3: return "CAN'T TELL", 2, f"statuses {a[0]}, {b[0]}, {c[0]}"
    place, n = rows(a[1])
    if not n: return "CAN'T TELL", 2, f"no list of results in the answer to {real!r}"
    (pb, nb), (pc, nc) = rows(b[1], place), rows(c[1], place)
    where = place if isinstance(place, str) else ".".join(place) or "the list"
    seen = f"rows in {where}: {real} {n}, {word} {nb if pb is not None else '?'}, both {nc if pc is not None else '?'}"
    if pb is None or pc is None: return "CAN'T TELL", 2, seen + " | one answer has no such list"
    if nb: return "FINDS NONSENSE", 1, seen
    if not nc: return "WANTS BOTH", 0, seen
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
