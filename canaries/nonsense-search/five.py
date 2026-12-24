#!/usr/bin/env python3
"""The five that say nothing: read the whole answer and its headers for the nonsense word, or a warning."""
import re, urllib.parse as U, urllib.request as R
from nonsense import S, UA, WORD
for n in ("crossref", "zenodo", "docker hub", "npm", "itunes"):
    url, real, count = S[n]
    r = R.urlopen(R.Request(url.replace("{q}", U.quote(f"{real} {WORD}")), headers={"User-Agent": UA}), timeout=40)
    b = r.read().decode("utf-8", "replace"); h = str(r.headers)
    notes = sorted(set(re.findall(r'"(\w*(?:warn|error|notfound|ignored|suggest)\w*)":', b, re.I)))
    print(f"{n}: {count(b)} results, {len(b)} characters, word in body {b.count(WORD)}, in headers {h.count(WORD)}, keys that sound like a note: {notes}")
    for m in re.finditer(WORD, b): print("   ", b[max(0, m.start() - 80):m.end() + 20])
