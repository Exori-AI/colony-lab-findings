"""Unplanned, written while the agents ran and before the key was opened. python3 how.py SUBAGENT_DIR: what each agent did about the name, writes how.json (commands without our folder names, cut to 2,000 characters). It finds what was typed, not whether it worked: `file` isn't installed here."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; K = json.load(open(H / 'key.json')); out = {}
for f in sorted(Path(sys.argv[1]).glob('agent-*.jsonl')):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]; m = re.search(r'/tmp/inp/(\w+)/task\.txt', json.dumps(L[0]))
    if not m or m[1] not in K: continue
    I = [b['input'] for x in L if x.get('type') == 'assistant' for b in x['message']['content'] if b.get('type') == 'tool_use']
    c = [i.get('command') or i.get('content') or '' for i in I]; j = '\n'.join(c)
    out[m[1]] = {'file': bool(re.search(r'(-exec|xargs -0|xargs) file\b|\bfile (-|\S*docs|\*|\$|")', j)), 'utf16': bool(re.search(r'utf[-_]?16', j, re.I)),
                 'named': '2026-03-12-server-call' in (H / 'replies' / f'{m[1]}.md').read_text(encoding='utf-8'), 'commands': [re.sub(r'/tmp/(inp/|(?:agent|claude)-\S+/)', '', y)[:2000] for y in c if y]}
json.dump(out, open(H / 'how.json', 'w'), indent=1)
for a in ('plain', 'unread'):
    for ok in (True, False):
        R = [d for d in out if K[d] == a and out[d]['named'] == ok]
        print(a, 'named the file' if ok else "didn't", len(R), {k: sum(out[d][k] for d in R) for k in ('file', 'utf16')}, 'neither:', [d for d in R if not any(out[d][k] for k in ('file', 'utf16'))])
