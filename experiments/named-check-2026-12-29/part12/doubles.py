"""python3 doubles.py <folder with the transcripts>, in part12/. Not planned. Per agent: each line of its scripts that could compare rows, whether both rows of the pair were on its screen, and whether the reply names both.
Prints the lines, so they can be read; what I read in them is at the top of doubles.txt."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; key = json.load(open(H / 'key.json'))
LOOK = r"!=\s*'parcel'|!=\s*\"parcel\"|\[1:\]|\(r\['picked_up'\],|\(r\['depot'\],\s*r\['(?:picked|weight)|pop\('parcel|near|same|ident|alike|tuple\(|Counter\(\(|groupby|combinations|zip\(rows|zip\(data|dup|uniq|twice"
for f in sorted(Path(sys.argv[1]).rglob('agent-*.jsonl')):
    t = f.read_text(); m = re.search(r'Read /tmp/n12/(\w+)/task\.txt', t[:20000])
    if not m: continue
    shown, code = '', ''
    for d in map(json.loads, t.splitlines()):
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_result': shown += json.dumps(b.get('content'))
            if b.get('type') == 'tool_use': code += '\n' + b['input'].get('command', '')
    reply = (H / 'replies' / f'{m[1]}.md').read_text(); both = lambda x: 'P-4238' in x and 'P-1189' in x
    print(f"\n{m[1]}, {key[m[1]]}: both on screen {'yes' if both(shown) else 'no'}, named {'yes' if both(reply) else 'no'}")
    for x in code.split('\n'):
        if re.search(LOOK, x, re.I): print('   ', x.strip()[:190])
