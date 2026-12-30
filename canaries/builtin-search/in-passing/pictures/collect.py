"""Copies each agent's last message out of its transcript, unedited, into replies/. python3 collect.py SUBAGENT_DIR [pilot], in pictures/
With pilot it takes the four pilot runs and writes them to pilot/. runs.json gets the launch line, the model that answered, the number of tool calls and which pictures the Read tool opened."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; PILOT = sys.argv[2:] == ['pilot']
codes = [c for f in H.glob('pilot-*.json') for c in json.load(open(f))] if PILOT else json.load(open(H / 'codes.json'))
if PILOT: H = H / 'pilot'
(H / 'replies').mkdir(parents=True, exist_ok=True); runs = {}
for f in sorted(Path(sys.argv[1]).glob('agent-*.jsonl')):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    m = re.search(r'/tmp/inp/(\w+)/task\.txt', first)
    if not m or m[1] not in codes: continue
    d = m[1]
    if d in runs: print(d, 'ran twice')
    A = [x['message'] for x in L if x.get('type') == 'assistant']
    said = [b['text'] for a in A for b in a['content'] if b.get('type') == 'text']
    if not said or A[-1].get('stop_reason') not in ('end_turn', None) or A[-1]['content'][-1].get('type') != 'text': print(d, 'not finished', A[-1].get('stop_reason') if A else 'no answer'); continue
    (H / 'replies' / f'{d}.md').write_text(said[-1], encoding='utf-8')
    runs[d] = {'launched_with': first.strip(), 'answered_by': sorted({a['model'] for a in A}), 'tool_calls': sum(b.get('type') == 'tool_use' for a in A for b in a['content']), 'opened': sorted({Path(b['input']['file_path']).name for a in A for b in a['content'] if b.get('type') == 'tool_use' and b['name'] == 'Read' and b['input'].get('file_path', '').endswith('.png')})}
    if A[-1].get('stop_reason') is None: runs[d]['note'] = 'ends in text, no stop reason in the transcript'
json.dump(runs, open(H / 'runs.json', 'w'), indent=1)
print(len(runs), 'of', len(codes), 'collected; launch lines:', len({r['launched_with'].replace(d, 'CODE') for d, r in runs.items()}), '; no stop reason:', [d for d in runs if 'note' in runs[d]])
