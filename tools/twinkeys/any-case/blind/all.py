"""Every pair of single characters that Go or twinkeys --any-case takes for the same letter, compared. go run all.go > all.txt; python3 all.py"""
import collections, itertools, os, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..'))
from twinkeys import fold
lines = open(os.path.join(H, 'all.txt')).read().splitlines()
go = {int(a, 16): int(b, 16) for a, b in (l.split('\t') for l in lines if not l.startswith('#'))}
def pairs(key):
    groups = collections.defaultdict(list)
    for c in range(0x110000):
        if not 0xD800 <= c < 0xE000: groups[key(c)].append(c)
    return {p for g in groups.values() for p in itertools.combinations(g, 2)}
G, T = pairs(lambda c: go.get(c, c)), pairs(lambda c: fold(chr(c)))
print(lines[0][2:], 'in Go,', unicodedata.unidata_version, 'in Python;', len(G), 'pairs in Go,', len(T), 'in twinkeys')
for what, s in (('only Go', G - T), ('only twinkeys', T - G)):
    print(what, len(s))
    for a, b in sorted(s): print(f"  {a:04X} {b:04X} {unicodedata.name(chr(a), '(not in this Python)')} / {unicodedata.name(chr(b), '(not in this Python)')}")
sys.exit(G != T)
