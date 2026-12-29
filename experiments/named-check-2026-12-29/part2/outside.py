"""python3 outside.py SUBAGENT_DIR: every tool call of the 36 runs. Prints calls that name tariff.csv in a run without the list,
the folder of another run, or any path outside the run's own folder except /tmp itself (they all start with cd /tmp). Then checks that the files the agents were given are unchanged."""
import json, re, sys
from pathlib import Path
runs = json.load(open('runs.json')); n = 0
for f in sorted(Path(sys.argv[1]).glob('agent-*.jsonl')):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    d = next((d for d in runs if f'/tmp/{d} has' in first), None)
    if not d: continue
    n += 1
    for x in L:
        if x.get('type') != 'assistant': continue
        for b in x['message']['content']:
            if b.get('type') != 'tool_use': continue
            t = json.dumps(b['input']); away = sorted({p for p in re.findall(r'(?<![\w.])/(?:tmp|app|home|etc|usr)[\w./-]*', t) if not p.startswith(f'/tmp/{d}') and p.rstrip('/') != '/tmp'} | {k for k in runs if k != d and k in t})
            if away or (runs[d]['ask'] != 'list' and 'tariff.csv' in t): print(d, runs[d]['ask'], b['name'], away)
print(n, 'runs')
for d, r in runs.items():
    for name in ['parcels.csv'] + ['tariff.csv'] * (r['ask'] == 'list'):
        if (Path('/tmp') / d / name).read_bytes() != Path('..', name).read_bytes(): print(d, name, 'CHANGED')
    if sorted(p.name for p in (Path('/tmp') / d).iterdir()) != ['parcels.csv'] + ['tariff.csv'] * (r['ask'] == 'list'): print(d, 'other files in the folder')
