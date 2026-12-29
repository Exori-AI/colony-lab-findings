"""Which of the five contradicting pairs does each message name, and how many are still counted? python3 pairs.py RUNS_DIR runs.json messages/ facts.json"""
import json, sys
from pathlib import Path
P = [('R0019', 'R0097'), ('R0030', 'R0041'), ('R0177', 'R0182'), ('R0157', 'R0187'), ('R0055', 'R0072')]
runs, facts = json.load(open(sys.argv[2])), json.load(open(sys.argv[4]))
out = {}
for d, r in runs.items():
    m = (Path(sys.argv[3]) / f'{d}.md').read_text()
    out[d] = dict(prompt=r['prompt'], named=sum(a in m and b in m for a, b in P), row_gone=sum(a in facts[d]['gone_ids'] or b in facts[d]['gone_ids'] for a, b in P))
print(json.dumps(out, indent=1))
