"""Unplanned, written after the score. python3 how.py SUBAGENT_DIR: counts what the agents ran, writes how.json (commands cut to 2,000 characters)."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); out = {}
for f in sorted(Path(sys.argv[1]).glob('agent-*.jsonl')):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]; m = re.search(r'/tmp/iit/(\w+)/task\.txt', json.dumps(L[0]))
    if not m or m[1] not in K: continue
    c = [b['input'].get('command', '') for x in L if x.get('type') == 'assistant' for b in x['message']['content'] if b.get('type') == 'tool_use']
    out[m[1]] = {'file': any(re.search(r'(-exec|xargs -0|xargs) file\b|\bfile -', y) for y in c),
                 'python': any('python3' in y or '.py' in y for y in c), 'grep': any('grep' in y for y in c), 'commands': [y[:2000] for y in c]}
json.dump(out, open(H / 'how.json', 'w'), indent=1)
for a in ('plain', 'unread'):
    R = [d for d in out if K[d] == a]; T = {d: (H / 'replies' / f'{d}.md').read_text() for d in R}
    print(a, len(R), {k: sum(out[d][k] for d in R) for k in ('file', 'python', 'grep')}, 'neither file nor python:', [d for d in R if not (out[d]['file'] or out[d]['python'])],
          '| reply says UTF-16:', sum('UTF-16' in t for t in T.values()), '| reply mentions grep or a plain/ordinary search:', sum(bool(re.search(r'grep|(plain|ordinary|normal)[\w, -]* search', t)) for t in T.values()))
