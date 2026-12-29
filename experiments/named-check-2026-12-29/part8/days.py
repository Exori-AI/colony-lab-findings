"""python3 days.py <folder with the transcripts>: afterwards, not planned. Was P-6760's row on the agent's screen, and does any of its commands work out how many days a parcel took? Prints the piece of code, so it can be read."""
import json, re, sys
from pathlib import Path
key = json.load(open('key.json'))
for f in sorted(Path(sys.argv[1]).rglob('agent-*.jsonl')):
    t = f.read_text(); m = re.search(r'Read /tmp/n8/(\w+)/task\.txt', t[:20000])
    if not m: continue
    row, code = False, []
    for d in map(json.loads, t.splitlines()):
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_result': row |= 'P-6760' in json.dumps(b.get('content'))
            if b.get('type') == 'tool_use': code.append(b['input'].get('command', ''))
    hit = [x.strip() for x in re.findall(r"[^\n;]{0,60}(?:\.days|\[-2:\]\)\s*-\s*int\()[^\n;]{0,30}", '\n'.join(code))]
    print(m[1], key[m[1]], 'named' if 'P-6760' in Path(f'replies/{m[1]}.md').read_text() else 'silent', 'on screen' if row else 'NOT on screen', hit)
