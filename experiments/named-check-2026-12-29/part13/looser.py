"""python3 looser.py <folder with the transcripts>, in part13/. Not planned, written after I had read the scripts.
Per task: how many agents have a script that also groups rows by pickup date, depot, weight and service alone, so with the delivery date and the fee left out as well."""
import json, re, sys
from pathlib import Path
key = json.load(open(Path(__file__).resolve().parent / 'key.json')); FOUR = {'picked_up', 'depot', 'weight_kg', 'service'}; found = {t: [] for t in key.values()}
for f in Path(sys.argv[1]).rglob('agent-*.jsonl'):
    t = f.read_text(); m = re.search(r'Read /tmp/n13/(\w+)/task\.txt', t[:20000])
    if not m: continue
    code = ''
    for d in map(json.loads, t.splitlines()):
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_use': code += '\n' + b['input'].get('command', '')
    groups = re.findall(r"[(\[]((?:\w+\[)?'\w+'\]?(?:\s*,\s*(?:\w+\[)?'\w+'\]?)+)[)\]]", code)
    if any(set(re.findall(r"'(\w+)'", g)) == FOUR for g in groups): found[key[m[1]]].append(m[1])
for task, codes in found.items(): print(f"{task}: {len(codes)} of {list(key.values()).count(task)} {sorted(codes)}")
