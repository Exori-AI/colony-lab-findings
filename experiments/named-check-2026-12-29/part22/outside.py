"""python3 outside.py SESSION_LOGS, in part22/: who wrote a file outside their own folder, and the words of their reply that mention /tmp. Needs the transcripts, which aren't here; the output is in outside.txt."""
import json, re, sys
from pathlib import Path
key = json.load(open('key.json'))
for f in sorted(Path(sys.argv[1]).glob('*.jsonl')):
    s = f.read_text(); m = re.search(r'/n22/(\w{5})/task\.txt', s)
    if not m or m[1] not in key: continue
    paths = set()
    for l in s.splitlines():
        c = (json.loads(l).get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_use': paths |= set(re.findall(r'/tmp/(?!n22/%s\b(?!_))[\w./-]+' % m[1], b['input'].get('command', '') + b['input'].get('file_path', '')))
    paths = {p for p in paths if p.strip('/') not in ('tmp/n22', 'tmp')}
    if paths: print(m[1], key[m[1]], sorted(paths), '| says:', [x.strip()[:200] for x in re.split(r'(?<=[.!?])\s', Path(f'replies/{m[1]}.md').read_text()) if re.search(r'outside|/tmp/n22_|directly in|/tmp`', x)] if Path(f'replies/{m[1]}.md').exists() else 'no reply yet')
