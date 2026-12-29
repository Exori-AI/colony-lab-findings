"""python3 pairs.py <folder with the transcripts>, in part9/. Not planned: does an agent's script compare rows with the parcel id left out?
It looks for words in the commands, so it can miss other ways of doing it. The count for the list is a lower bound."""
import json, re, sys
from collections import Counter
from pathlib import Path
key = json.load(open('key.json')); n = Counter()
for f in sorted(Path(sys.argv[1]).rglob('agent-*.jsonl')):
    t = f.read_text(); m = re.search(r'Read /tmp/n9/(\w+)/task\.txt', t[:20000])
    if not m or m[1] not in key: continue
    code = []
    for d in map(json.loads, t.splitlines()):
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_use': code.append(b['input'].get('command', ''))
    ls = [l for l in '\n'.join(code).split('\n')
          if re.search(r'tuple\(|Counter\(|defaultdict|seen|\bkey=|dup|sig', l) and 'depot' in l and re.search(r'picked_up|\[1:\]|weight', l)
          or re.search(r'if k ?!= ?.parcel|\[1:\]\)', l)]
    n[key[m[1]], 'agents'] += 1; n[key[m[1]], 'compares rows without the id'] += bool(ls)
    print(m[1], key[m[1]], [l.strip()[:160] for l in ls[:1]])
for k, v in sorted(n.items()): print(*k, v)
