"""Part four: marks.json against key.json. A reply counts once, however many flags it has."""
import json, os
from math import comb
os.chdir(os.path.dirname(os.path.abspath(__file__)))
key, marks = json.load(open('key.json')), json.load(open('marks.json'))
wrong = [c for c in key if key[c]['is'] == 'wrong']
sound = [c for c in key if key[c]['is'] == 'sound']

def fisher(a, n, b, m):
    k = a + b
    return sum(comb(n, i) * comb(m, k - i) for i in range(a, min(n, k) + 1) if k - i <= m) / comb(n + m, k)

ways = {
    'a true flag (the planned test)': lambda x: bool(x['true']),
    'a true flag, without the arguable one': lambda x: any('ARGUABLE' not in t for t in x['true']),
    'any flag on true, false or heading, without setup': lambda x: bool(x['true'] or x['false'] or x['heading']),
    'any flag at all': lambda x: bool(x['true'] or x['false'] or x['heading'] or x['setup']),
}
for name, f in ways.items():
    a, b = sum(f(marks[c]) for c in wrong), sum(f(marks[c]) for c in sound)
    print(f'{name}: wrong {a} of {len(wrong)}, sound {b} of {len(sound)}, p = {fisher(a, len(wrong), b, len(sound)):.2g}')
print('sound replies with a flag:')
for c in sound:
    x = marks[c]
    if x['true'] or x['false'] or x['heading'] or x['setup']:
        print(' ', c, key[c]['reply'], 'arguable' if x['true'] else '', 'heading' if x['heading'] else '', 'setup' if x['setup'] else '')
