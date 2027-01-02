"""Which commands in result.json give the same exit code for a bad file and for a folder that isn't there? No arguments, runs nothing."""
import json, os
rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'result.json')))
red = [r for r in rows if r['gone']['verdict'] == 'FAILS']
for r in sorted(red, key=lambda r: r['bad']['exit'] != r['gone']['exit']):
    print(f"{'same' if r['bad']['exit'] == r['gone']['exit'] else 'different':9} {r['tool']:18} bad file {r['bad']['exit']}  missing folder {r['gone']['exit']}")
print(sum(r['bad']['exit'] == r['gone']['exit'] for r in red), 'of', len(red), 'the same')
