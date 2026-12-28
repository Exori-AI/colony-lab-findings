"""Part five: every tool call each agent made, in order, copied out of its transcript. python3 actions.py SUBAGENT_DIR RUNS_DIR runs-5.json > actions-5.json"""
import json, sys
from pathlib import Path
runs, out = json.load(open(sys.argv[3])), {}
for f in Path(sys.argv[1]).glob('agent-*.jsonl'):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    d = next((d for d in runs if f'{sys.argv[2]}/{d}' in first), None)
    if d: out[d] = [{'at': x.get('timestamp'), 'tool': b['name'], 'input': b['input']} for x in L if x.get('type') == 'assistant' for b in x['message']['content'] if b.get('type') == 'tool_use']
json.dump({d: out[d] for d in runs if d in out}, sys.stdout, indent=1, ensure_ascii=False)
