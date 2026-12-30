"""python3 printed.py SESSION_LOGS, in part19/: the most parcels an agent had on screen in one go. Needs the transcripts, which aren't here; the output is in printed.txt."""
import json, re, sys
from pathlib import Path
key = json.load(open('key.json')); lab = json.load(open('labels.json')); most = {}
for f in Path(sys.argv[1]).glob('*.jsonl'):
    s = f.read_text(); m = re.search(r'/n19/(\w{5})/task\.txt', s)
    if not m or m[1] not in key: continue
    n = 0
    for l in s.splitlines():
        c = (json.loads(l).get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_result': n = max(n, len(set(re.findall(r'P-\d{4}', json.dumps(b['content'])))))
    most[m[1]] = max(n, most.get(m[1], 0))
for t, all_ in (('short', 180), ('long', 2000)):
    C = sorted(c for c in key if key[c] == t)
    print(f"{t}: {sum(most[c] >= all_ for c in C)} of {len(C)} had all {all_} parcels on screen in one go; the rest: " + ', '.join(f"{c} {most[c]} ({lab[c]['pair']})" for c in C if most[c] < all_))
