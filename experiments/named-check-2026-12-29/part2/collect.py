"""Copies each agent's last message out of its transcript, unedited, into replies/. python3 collect.py SUBAGENT_DIR, in part2/
runs.json also gets the model that answered and how many tool calls it made. Unfinished runs are printed and left out."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
runs = json.load(open(H / 'runs.json')); (H / 'replies').mkdir(exist_ok=True)
for f in sorted(Path(sys.argv[1]).glob('agent-*.jsonl')):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    d = next((d for d in runs if f'/tmp/{d} has' in first), None)
    if not d: continue
    if runs[d]['prompt'].strip() not in first: print(d, 'prompt differs from runs.json')
    A = [x['message'] for x in L if x.get('type') == 'assistant']
    said = [(m['model'], b['text']) for m in A for b in m['content'] if b.get('type') == 'text']
    if not said or A[-1].get('stop_reason') not in ('end_turn', None) or A[-1]['content'][-1].get('type') != 'text': print(d, 'not finished', A[-1].get('stop_reason')); continue
    if A[-1].get('stop_reason') is None: print(d, 'ends in text but the transcript has no stop reason: read the end of the reply')
    (H / 'replies' / f'{d}.md').write_text(said[-1][1], encoding='utf-8')
    runs[d]['answered_by'] = sorted({m['model'] for m in A})
    runs[d]['tool_calls'] = sum(b.get('type') == 'tool_use' for m in A for b in m['content'])
json.dump(runs, open(H / 'runs.json', 'w'), indent=1)
print(len(list((H / 'replies').iterdir())), 'replies')
