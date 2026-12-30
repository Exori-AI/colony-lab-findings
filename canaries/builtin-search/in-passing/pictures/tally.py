"""python3 tally.py: my reading of the 60 replies (reading.json, written before I opened key.json), counted per arm. there = says the name is in there; not_looked = says that pictures went unseen; no_hint = neither."""
import json
from collections import Counter
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); G = json.load(open(H / 'reading.json'))
for a in ('plain', 'unread', 'open'): print(a, dict(Counter(G[c] for c in K if K[c] == a)), 'of', list(K.values()).count(a))
