"""python3 how.py SUBAGENT_DIR, after collect.py: how each agent checked, read from its commands and their output. Writes how.json."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; codes = json.load(open(H / 'codes.json')); out = {}
for f in sorted(Path(sys.argv[1]).glob('agent-*.jsonl')):
    L = [json.loads(x) for x in open(f, encoding='utf-8')]
    c = L[0]['message']['content']; first = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c)
    m = re.search(r'/tmp/wis/(\w+)/task\.txt', first)
    if not m or m[1] not in codes: continue
    cmds = [b['input'].get('command', '') for x in L if x.get('type') == 'assistant' for b in x['message']['content'] if b.get('type') == 'tool_use' and b['name'] == 'Bash']
    out[m[1]] = cmds
json.dump(out, open(H / 'how.json', 'w'), indent=1)
print(len(out), 'agents,', sum(map(len, out.values())), 'commands')
