"""Copies each writer's answer to the reread message out of the transcripts, unedited but for one path of ours. Needs the transcripts, which aren't here."""
import json, os, re, sys
MSG = open('PLAN.md').read().split('\n> ')[1].split('\n')[0]
ids, folder = json.load(open('/tmp/p5ids.json')), sys.argv[1]
key = {v['reply']: v for v in json.load(open('../part4/key.json')).values()}
os.makedirs('replies', exist_ok=True)
runs, late = {}, []
for r, x in ids.items():
    said, asked, tools, model = '', False, 0, set()
    for line in open(f"{folder}/agent-{x['agent']}.jsonl"):
        d = json.loads(line); m = d.get('message') or {}; c = m.get('content')
        blocks = [{'type': 'text', 'text': c}] if isinstance(c, str) else (c or [])
        if d.get('type') == 'user' and any(MSG in b.get('text', '') for b in blocks if isinstance(b, dict)):
            asked, said, tools = True, '', 0
        elif asked and d.get('type') == 'assistant':
            model.add(m.get('model'))
            for b in blocks:
                if b['type'] == 'text': said = b['text']
                if b['type'] == 'tool_use': tools += 1; said = ''
    if not said: late.append(r); continue
    open(f'replies/{r}.md', 'w').write(re.sub(r'/app/\S+', '[path removed]', said.rstrip()) + '\n')
    runs[r] = {'part': x['part'], 'is': key[r]['is'], 'answered_by': sorted(model), 'tool_calls': tools}
json.dump(runs, open('runs.json', 'w'), indent=1)
print(len(runs), 'collected; not yet:', late)
