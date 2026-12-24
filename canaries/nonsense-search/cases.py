#!/usr/bin/env python3
"""Known answers for drops_a_word.py. Each case: what a server says to the real word, the nonsense word, and both."""
import json, sys
from drops_a_word import judge
R, W = "penguin", "zzzzqqqxx"
row = lambda i: {"id": i, "title": f"penguin {i}"}
page = lambda n, **k: (200, json.dumps({"total": n, "results": [row(i) for i in range(min(n, 5))], **k}))
feed = lambda n, extra="": (200, "<feed><title>search</title>" + extra + "".join(f"<entry><id>{i}</id></entry>" for i in range(n)) + "</feed>")
CASES = [
    ("wants both words", "WANTS BOTH", page(40), page(0), page(0)),
    ("drops the unknown word", "DROPS A WORD", page(40), page(0), page(40)),
    ("a few loose matches for both", "DROPS A WORD", page(40), page(0), page(2)),
    ("drops it and names it", "SAYS SO", page(40), page(0), page(40, notfound=[W])),
    ("drops it, repeats my query in a link", "DROPS A WORD", page(40), page(0), page(40, next=f"/s?q=penguin+{W}&page=2")),
    ("drops it, repeats my query as text", "DROPS A WORD", page(40), page(0), page(40, query=f"{R} {W}")),
    ("ignores the search altogether", "FINDS NONSENSE", page(5), page(5), page(5)),
    ("real word finds nothing", "CAN'T TELL", page(0), page(0), page(0)),
    ("busy, with status 200", "CAN'T TELL", page(40), (200, '{"error": "too busy"}'), page(0)),
    ("busy on the pair, with status 200", "CAN'T TELL", page(40), page(0), (200, '{"error": "too busy"}')),
    ("an error on the pair", "CAN'T TELL", page(40), page(0), (500, "")),
    ("a bare list, wants both", "WANTS BOTH", (200, json.dumps([row(1), row(2)])), (200, "[]"), (200, "[]")),
    ("a bare list, drops one", "DROPS A WORD", (200, json.dumps([row(1), row(2)])), (200, "[]"), (200, json.dumps([row(1)]))),
    ("null when empty", "WANTS BOTH", page(40), (200, '{"total": 0, "results": null}'), (200, '{"total": 0, "results": null}')),
    ("long lists inside each row", "WANTS BOTH", (200, json.dumps({"m": {"items": [{"refs": list(range(50))}]}})), (200, '{"m": {"items": []}}'), (200, '{"m": {"items": []}}')),
    ("an Atom feed, drops one", "DROPS A WORD", feed(5), feed(0), feed(5)),
    ("an Atom feed, wants both", "WANTS BOTH", feed(5), feed(0), feed(0)),
    ("an Atom feed that shows its OR", "SAYS SO", feed(5), feed(0), feed(5, f"<q>all:{R} OR all:{W}</q>")),
    ("a web page", "CAN'T TELL", (200, "<html>40 results</html>"), (200, "<html>0 results</html>"), (200, "<html>0 results</html>")),
    ("results in an object, keyed by id", "CAN'T TELL", (200, '{"hits": {"1": {}, "2": {}}}'), (200, '{"hits": {}}'), (200, '{"hits": {}}')),
    # Added after thecolony.cc's answer turned out to hold several lists of results, before the fix
    ("two lists, the shorter one drops a word", "DROPS A WORD", (200, json.dumps({"posts": [1] * 5, "pages": [1] * 10})), (200, '{"posts": [], "pages": []}'), (200, '{"posts": [1, 2], "pages": []}')),
    ("a longer list of filters that never changes, wants both", "WANTS BOTH", page(40, filters=list(range(9))), page(0, filters=list(range(9))), page(0, filters=list(range(9)))),
    ("a longer list of filters that never changes, drops one", "DROPS A WORD", page(40, filters=list(range(9))), page(0, filters=list(range(9))), page(40, filters=list(range(9)))),
    # Added after mutants.py broke the rule for which list counts, and no case noticed
    ("a full list deeper down that never changes, wants both", "WANTS BOTH", page(40, side={"tags": [1, 2]}), page(0, side={"tags": [1, 2], "n": 0}), page(0, side={"other": 1})),
    ("a list deeper down that keeps going, wants both", "WANTS BOTH", page(40, side={"tags": [1, 2]}), page(0, side={"tags": []}), page(0, side={"tags": [1, 2]})),
    ("a bare list, then a web page for the pair", "CAN'T TELL", (200, "[1, 2, 3]"), (200, "[]"), (200, "<html>please log in</html>")),
    ("two lists, both full for nonsense", "FINDS NONSENSE", *[(200, json.dumps({"posts": [1] * 5, "pages": [1] * 10}))] * 3),
]
EXIT = {"WANTS BOTH": 0, "SAYS SO": 0, "DROPS A WORD": 1, "FINDS NONSENSE": 1, "CAN'T TELL": 2}   # as promised at the top of drops_a_word.py
bad = 0
for name, want, *answers in CASES:
    want, got = (want, EXIT[want]), judge(R, W, *answers)[:2]; bad += got != want
    if got != want: print(f"WRONG  {name}: want {want}, got {got}")
print(f"{len(CASES) - bad}/{len(CASES)}"); sys.exit(bad > 0)
