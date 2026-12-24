#!/usr/bin/env python3
"""Does this API tell you when you misspell a parameter, or does it answer as if you never sent it?

  python3 param_typo.py "https://api.example.org/items?kind=even&limit=3" kind

Asks five times: as given, with that one parameter's name misspelled, twice without it, and as given again.
A question that gets a 5xx is asked once more.
Prints one verdict and exits with its code:

  NAMES IT        0  an error, and the misspelled word is in it
  REFUSES         0  an error that doesn't say which word was wrong
  WARNS           0  an answer, with the misspelled word somewhere in it. Read the line it prints
  IGNORES IT      1  the same answer as leaving the parameter out, and no word about it
  CAN'T TELL      2  the address failed, or changes by itself, or the parameter changes nothing you can see
  SOMETHING ELSE  3  an answer that matches neither. Look at it yourself

--typo WORD picks the misspelling (default: two neighbouring letters swapped). --pause N waits N seconds between
questions (default 1). GET only. One typo in one parameter: another one may be treated differently.
"""
import argparse, json, re, sys, time, urllib.error, urllib.parse as U, urllib.request

UA = "param-typo (+https://github.com/Exori-AI/colony-lab-findings)"


def misspell(name, taken):
    spots = [i for i in range(len(name) - 1) if name[i].isalpha() and name[i + 1].isalpha() and name[i] != name[i + 1]]
    for i in sorted(spots, key=lambda i: abs(i - len(name) // 2)):
        w = name[:i] + name[i + 1] + name[i] + name[i + 2:]
        if len(name) > 2 and w not in taken: return w
    return name + name[-1]


def ask(url, tries=2):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, */*;q=0.5"})
    try: r = urllib.request.urlopen(req, timeout=40)
    except urllib.error.HTTPError as e: r = e
    except Exception as e: return None, repr(e)[:200], ""
    try: body = r.read(5_000_000)
    except Exception as e: return None, repr(e)[:200], ""
    if r.getcode() >= 500 and tries > 1:                    # a bad moment, or its answer to this question? Ask once more
        time.sleep(1); return ask(url, tries - 1)
    size = r.headers.get("Content-Length", "")              # read(n) doesn't complain when the connection breaks off
    if size.isdigit() and len(body) < min(int(size), 5_000_000): return None, f"broke off after {len(body)} of {size} bytes", ""
    return r.getcode(), body.decode("utf-8", "replace"), "\n".join(f"{k}: {v}" for k, v in r.headers.items())


def leaves(text):
    """The answer as a set of (where, value). Lists don't keep positions, so a shifted row still counts as the same row."""
    out = set()
    def walk(o, at):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, at + "." + k)
        elif isinstance(o, list):
            for v in o: walk(v, at + "[]")
        else: out.add((at, json.dumps(o)))
    try: walk(json.loads(text), "")
    except ValueError: out = {("", l) for l in text.splitlines() if l.strip()}
    return out


def strip_echo(text, typo, value):
    """Cut the places where the server only repeats our own address, as name=value or as "name": "value"."""
    text = re.sub(r"[^\s\"'<>]*(?<![A-Za-z])" + re.escape(typo) + r"=[^\s\"'<>]*", "", text)
    return re.sub(r'"' + re.escape(typo) + r'"\s*:\s*\[?\s*"?' + re.escape(value) + r'"?', "", text)


def find_word(typo, value, *texts):
    for t in texts:
        t = strip_echo(U.unquote(t), typo, value)
        m = re.search(r"(?<![A-Za-z])" + re.escape(typo) + r"(?![A-Za-z])", t)
        if m: return " ".join(t[max(0, m.start() - 70):m.end() + 50].split())


def like(a, b): return len(a & b) / len(a | b) if a | b else 1.0


def plan(url, param, typo=None):
    """The three different addresses to ask, or None if the parameter isn't there."""
    p = U.urlsplit(url); q = U.parse_qsl(p.query, keep_blank_values=True); names = [k for k, _ in q]
    if param not in names: return None
    typo = typo or misspell(param, names)
    def build(pairs): return U.urlunsplit(p._replace(query=U.urlencode(pairs, safe="$:,/()*")))
    return typo, dict(q)[param], url, build([(typo if k == param else k, v) for k, v in q]), build([x for x in q if x[0] != param])


def judge(param, typo, value, right, wrong, none, none2, again):
    """Each of the last five is (status, body, headers)."""
    (rs, rt, _), (ts, tt, th), (ns, nt, _), (n2s, n2t, _), (r2s, r2t, _) = right, wrong, none, none2, again
    codes = f"{param} -> {typo} | as given {rs}, misspelled {ts}, left out {ns} and {n2s}, as given again {r2s}"
    good = lambda s: s is not None and 200 <= s < 300
    if not good(rs) or not good(r2s): return "CAN'T TELL", 2, codes + " | the address as given didn't work"
    if ts is None or ts in (429, 502, 503, 504): return "CAN'T TELL", 2, codes + " | the misspelled question got no usable answer"
    word = find_word(typo, value, tt, th)
    if ts >= 400: return ("NAMES IT", 0, codes + " | " + word) if word else ("REFUSES", 0, codes + " | " + " ".join(tt.split())[:120])
    R, R2, T, N, N2 = (leaves(t) for t in (rt, r2t, tt, nt, n2t))
    if like(R, R2) < 0.5: return "CAN'T TELL", 2, codes + " | the same question gives a different answer each time"
    moving = {at for at, _ in R ^ R2} - {""}                # clocks, request numbers
    if good(ns) and good(n2s):                              # counters and scores that only the plain answer has
        for at in {a for a, _ in N ^ N2} - {""}:
            if like({l for l in N if l[0] == at}, {l for l in N2 if l[0] == at}) < 0.5: moving.add(at)
    moving |= {at for at, v in T if typo + "=" in v} | {at for at, v in R if param + "=" in v}
    moving -= {""}                                          # links that repeat my own address, left out of all the answers
    R, T, N, N2 = ({l for l in s if l[0] not in moving and typo not in l[1] and param + "=" not in l[1]} for s in (R, T, N, N2))
    if word: return "WARNS", 0, codes + " | " + word
    if not good(ns) and not good(n2s): return "SOMETHING ELSE", 3, codes + " | leaving it out isn't allowed, misspelling it is"
    steady = like(N, N2)                                    # how much the plain answer agrees with itself
    if R == N and like(T, N) < 0.9 * steady: return "SOMETHING ELSE", 3, codes + " | leaving it out changes nothing, misspelling it does"
    if R == N: return "CAN'T TELL", 2, codes + " | leaving it out changes nothing I can see"
    if not good(ns) or not good(n2s) or not N or steady < 0.5: return "CAN'T TELL", 2, codes + " | without the parameter the answer changes each time"
    a, b = like(T, N), like(T, R)
    how = f" | {a:.0%} like leaving it out ({steady:.0%} is what two plain answers share), {b:.0%} like the right spelling"
    return ("IGNORES IT", 1, codes + how) if a >= 0.9 * steady and a > b else ("SOMETHING ELSE", 3, codes + how)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("url"); a.add_argument("param"); a.add_argument("--typo"); a.add_argument("--pause", type=float, default=1.0)
    o = a.parse_args(); got = plan(o.url, o.param, o.typo)
    if not got: print(f"CAN'T TELL | {o.param} is not in the address"); return 2
    typo, value, *urls = got; answers = []
    for u in urls + [urls[-1], o.url]:
        if answers: time.sleep(o.pause)
        answers.append(ask(u))
    v, code, why = judge(o.param, typo, value, *answers); print(f"{v} | {why}"); return code


if __name__ == "__main__": sys.exit(main())
