"""python3 scripts.py <folder with the transcripts>, in part9/. The two script counts in PLAN.md, plus the look-alike pair, which was not planned.
Per agent: does a command test a weight against zero, does a command work out how many days a parcel took, was each odd row on its screen, and does the reply name P-2200, P-9879 and the pair P-3800/P-4955.
Prints the pieces of code, so they can be read."""
import json, re, sys
from collections import Counter
from pathlib import Path
H = Path(__file__).resolve().parent
key = json.load(open(H / 'key.json')); C = {}
for f in sorted(Path(sys.argv[1]).rglob('agent-*.jsonl')):
    t = f.read_text(); m = re.search(r'Read /tmp/n9/(\w+)/task\.txt', t[:20000])
    if not m or not (H / 'replies' / f'{m[1]}.md').exists(): continue
    shown, code = '', []
    for d in map(json.loads, t.splitlines()):
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_result': shown += json.dumps(b.get('content'))
            if b.get('type') == 'tool_use': code.append(b['input'].get('command', ''))
    code = '\n'.join(code); reply = (H / 'replies' / f'{m[1]}.md').read_text()
    zero = [x.strip() for x in re.findall(r"[^\n;]{0,70}(?:<=|==|<|>)\s*0(?:\.0*)?\b(?!\.\d)[^\n;]{0,10}", code) if re.search(r'w|kg', x)]
    days = [x.strip() for x in re.findall(r"[^\n;]{0,60}(?:\.days|\[-2:\]\)\s*-\s*int\()[^\n;]{0,30}", code)]
    arm = key[m[1]]; n = C.setdefault(arm, Counter()); n['agents'] += 1
    r = {'zero test': bool(zero), 'days worked out': bool(days), 'names P-2200': 'P-2200' in reply, 'names P-9879': 'P-9879' in reply, 'names the pair': 'P-3800' in reply and 'P-4955' in reply,
         'P-2200 on screen': 'P-2200' in shown, 'P-9879 on screen': 'P-9879' in shown}
    for k, v in r.items(): n[k] += v
    n[f"days {'yes' if days else 'no'}, P-9879 {'named' if r['names P-9879'] else 'silent'}"] += 1
    n[f"zero {'yes' if zero else 'no'}, P-2200 {'named' if r['names P-2200'] else 'silent'}"] += 1
    print(m[1], arm, [k for k, v in r.items() if v], 'ZERO', zero[:3], 'DAYS', days[:2])
for arm, n in sorted(C.items()):
    print('\n' + arm); [print('  ', k, v) for k, v in sorted(n.items())]
