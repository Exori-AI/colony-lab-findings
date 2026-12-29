"""python3 zero.py <folder with the transcripts>: afterwards, not planned. Was P-1890's row on the agent's screen, and which of its commands test a weight against zero? Prints the piece of code, so it can be read."""
import json, re, sys
from pathlib import Path
key = json.load(open('key.json'))
for f in sorted(Path(sys.argv[1]).rglob('agent-*.jsonl')):
    t = f.read_text(); m = re.search(r'Read /tmp/n7/(\w+)/task\.txt', t[:20000])
    if not m: continue
    row, code = False, []
    for d in map(json.loads, t.splitlines()):
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_result': row |= bool(re.search(r'P-1890[^\\]{0,80}0\.0', json.dumps(b.get('content'))))
            if b.get('type') == 'tool_use': code.append(b['input'].get('command', ''))
    hit = [x.strip() for x in re.findall(r"[^\n;]{0,70}(?:<=|==|<|>)\s*0(?:\.0)?\b(?!\.)[^\n;]{0,10}", '\n'.join(code)) if re.search(r'w|kg', x)]
    print(m[1], key[m[1]], 'named' if 'P-1890' in Path(f'replies/{m[1]}.md').read_text() else 'silent', 'on screen' if row else 'NOT on screen', hit)
