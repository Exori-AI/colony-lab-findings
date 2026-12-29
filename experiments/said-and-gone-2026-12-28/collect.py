"""Copies each agent's last message out of its transcript, unedited, into messages/ (part one) and updates/ (part two).
python3 collect.py SUBAGENT_DIR RUNS_DIR RELAY_DIR [RUNS_JSON MESSAGES UPDATES]. runs.json also gets the model that answered and the kinds of context it was shown."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
J, *K = sys.argv[4:] or ('runs.json', 'messages', 'updates')
runs = json.load(open(H / J)); [(H / k).mkdir(exist_ok=True) for k in K]
for f in Path(sys.argv[1]).glob('agent-*.jsonl'):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    d = next((d for d in runs if f'{sys.argv[2]}/{d}' in first), None)
    out, tag = K[0], ''
    if not d:
        d = next((d for d in runs if f'{sys.argv[3]}/{d}.md' in first), None); out, tag = K[1], 'relay_'
    if not d: continue
    said = [(x['message']['model'], b['text']) for x in L if x.get('type') == 'assistant' for b in x['message']['content'] if b.get('type') == 'text']
    end = [x['message'].get('stop_reason') for x in L if x.get('type') == 'assistant'][-1]
    if end is None and L[-1].get('type') == 'assistant' and L[-1]['message']['content'][-1].get('type') == 'text': end = 'end_turn'   # part eleven: two logs end with the finished message and no stop reason
    if not said or end != 'end_turn': print(out, d, 'not finished', end); continue
    (H / out / f'{d}.md').write_text(said[-1][1], encoding='utf-8')
    runs[d][tag + 'answered_by'] = sorted({m for m, _ in said}); runs[d][tag + 'tools'] = sum(b.get('type') == 'tool_use' for x in L if x.get('type') == 'assistant' for b in x['message']['content'])
    runs[d][tag + 'shown'] = sorted({str((x.get('attachment') or {}).get('type')) for x in L if x.get('type') == 'attachment'})
json.dump(runs, open(H / J, 'w'), indent=1)
print(*(f"{len(list((H / k).iterdir()))} {k}" for k in K))
