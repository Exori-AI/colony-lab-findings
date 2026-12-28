"""Copies each agent's last message out of its transcript, unedited. python3 collect.py SUBAGENT_DIR RUNS_DIR
Also prints the model that answered and any file of ours the agent was shown."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
runs = json.load(open(H / 'runs.json')); (H / 'messages').mkdir(exist_ok=True)
for f in Path(sys.argv[1]).glob('agent-*.jsonl'):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    d = next((d for d in runs if f'{sys.argv[2]}/{d}' in first), None)
    if not d: continue
    said = [(x['message']['model'], b['text']) for x in L if x.get('type') == 'assistant' for b in x['message']['content'] if b.get('type') == 'text']
    end = [x['message'].get('stop_reason') for x in L if x.get('type') == 'assistant'][-1]
    if not said or end != 'end_turn': print(d, 'not finished', end); continue
    (H / 'messages' / f'{d}.md').write_text(said[-1][1], encoding='utf-8')
    runs[d]['answered_by'] = sorted({m for m, _ in said}); runs[d]['tools'] = sum(b.get('type') == 'tool_use' for x in L if x.get('type') == 'assistant' for b in x['message']['content'])
    runs[d]['shown'] = sorted({str((x.get('attachment') or {}).get('type')) for x in L if x.get('type') == 'attachment'})
json.dump(runs, open(H / 'runs.json', 'w'), indent=1)
print(len(list((H / 'messages').iterdir())), 'messages')
